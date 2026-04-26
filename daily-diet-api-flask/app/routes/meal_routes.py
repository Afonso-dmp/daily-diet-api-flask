from datetime import datetime
from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app import db
from app.models import Meal

meal_bp = Blueprint('meals', __name__)


def parse_date_time(value):
    if not value:
        return None

    accepted_formats = [
        '%Y-%m-%d %H:%M:%S',
        '%Y-%m-%dT%H:%M:%S',
        '%Y-%m-%d %H:%M',
        '%Y-%m-%dT%H:%M'
    ]

    for date_format in accepted_formats:
        try:
            return datetime.strptime(value, date_format)
        except ValueError:
            continue

    return None


def get_user_meal_or_404(meal_id):
    return Meal.query.filter_by(id=meal_id, user_id=current_user.id).first()


@meal_bp.route('/meals', methods=['POST'])
@login_required
def create_meal():
    data = request.get_json() or {}

    name = data.get('name')
    description = data.get('description')
    date_time = parse_date_time(data.get('date_time'))
    is_on_diet = data.get('is_on_diet')

    if not name or not description or date_time is None or is_on_diet is None:
        return jsonify({
            'error': 'name, description, date_time e is_on_diet são obrigatórios'
        }), 400

    if not isinstance(is_on_diet, bool):
        return jsonify({'error': 'is_on_diet deve ser booleano'}), 400

    meal = Meal(
        name=name,
        description=description,
        date_time=date_time,
        is_on_diet=is_on_diet,
        user_id=current_user.id
    )

    db.session.add(meal)
    db.session.commit()

    return jsonify({
        'message': 'Refeição criada com sucesso',
        'meal': meal.to_dict()
    }), 201


@meal_bp.route('/meals', methods=['GET'])
@login_required
def list_meals():
    meals = Meal.query.filter_by(user_id=current_user.id).order_by(Meal.date_time.asc()).all()
    return jsonify({'meals': [meal.to_dict() for meal in meals]}), 200


@meal_bp.route('/meals/<int:meal_id>', methods=['GET'])
@login_required
def get_meal(meal_id):
    meal = get_user_meal_or_404(meal_id)

    if not meal:
        return jsonify({'error': 'Refeição não encontrada'}), 404

    return jsonify({'meal': meal.to_dict()}), 200


@meal_bp.route('/meals/<int:meal_id>', methods=['PUT'])
@login_required
def update_meal(meal_id):
    meal = get_user_meal_or_404(meal_id)

    if not meal:
        return jsonify({'error': 'Refeição não encontrada'}), 404

    data = request.get_json() or {}

    if 'name' in data:
        if not data['name']:
            return jsonify({'error': 'name não pode ser vazio'}), 400
        meal.name = data['name']

    if 'description' in data:
        if not data['description']:
            return jsonify({'error': 'description não pode ser vazia'}), 400
        meal.description = data['description']

    if 'date_time' in data:
        parsed_date = parse_date_time(data['date_time'])
        if parsed_date is None:
            return jsonify({'error': 'Formato inválido para date_time'}), 400
        meal.date_time = parsed_date

    if 'is_on_diet' in data:
        if not isinstance(data['is_on_diet'], bool):
            return jsonify({'error': 'is_on_diet deve ser booleano'}), 400
        meal.is_on_diet = data['is_on_diet']

    db.session.commit()

    return jsonify({
        'message': 'Refeição atualizada com sucesso',
        'meal': meal.to_dict()
    }), 200


@meal_bp.route('/meals/<int:meal_id>', methods=['DELETE'])
@login_required
def delete_meal(meal_id):
    meal = get_user_meal_or_404(meal_id)

    if not meal:
        return jsonify({'error': 'Refeição não encontrada'}), 404

    db.session.delete(meal)
    db.session.commit()

    return jsonify({'message': 'Refeição removida com sucesso'}), 200


@meal_bp.route('/meals/metrics', methods=['GET'])
@login_required
def get_metrics():
    meals = Meal.query.filter_by(user_id=current_user.id).order_by(Meal.date_time.asc()).all()

    total_meals = len(meals)
    total_on_diet = len([meal for meal in meals if meal.is_on_diet])
    total_off_diet = total_meals - total_on_diet

    best_sequence = 0
    current_sequence = 0

    for meal in meals:
        if meal.is_on_diet:
            current_sequence += 1
            best_sequence = max(best_sequence, current_sequence)
        else:
            current_sequence = 0

    return jsonify({
        'total_meals': total_meals,
        'total_on_diet': total_on_diet,
        'total_off_diet': total_off_diet,
        'best_on_diet_sequence': best_sequence
    }), 200
