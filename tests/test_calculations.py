import pytest
from app import create_app
from app.calculations import (
    calc_utilidad_bruta, 
    calc_utilidad_neta, 
    calc_flujo_caja, 
    calc_punto_equilibrio, 
    calc_margen_ganancia, 
    classify_margen, 
    classify_profit
)

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    # Ensure tables exist for tests
    from app.models import db
    with app.app_context():
        db.create_all()
    with app.test_client() as client:
        yield client

# Tests for individual calculation functions

def test_calc_utilidad_bruta():
    assert calc_utilidad_bruta(2000, 800) == 1200
    assert calc_utilidad_bruta(1000, 300) == 700
    assert calc_utilidad_bruta(500, 600) == -100

def test_calc_utilidad_neta():
    assert calc_utilidad_neta(1200, 600, 150) == 450
    assert calc_utilidad_neta(700, 400, 100) == 200
    assert calc_utilidad_neta(500, 600, 200) == -300

def test_calc_flujo_caja():
    assert calc_flujo_caja(2000, 600, 800, 150) == 450
    assert calc_flujo_caja(1000, 400, 300, 100) == 200
    assert calc_flujo_caja(500, 600, 200, 100) == -400

def test_calc_punto_equilibrio():
    assert abs(calc_punto_equilibrio(600, 800, 2000) - 1000) < 0.01
    assert calc_punto_equilibrio(100, 50, 0) == float('inf')
    assert calc_punto_equilibrio(100, 150, 100) == float('inf')  # variable costs >= income

def test_calc_margen_ganancia():
    assert calc_margen_ganancia(450, 2000) == 22.5
    assert calc_margen_ganancia(200, 1000) == 20.0
    assert calc_margen_ganancia(0, 1000) == 0
    assert calc_margen_ganancia(-100, 1000) == -10.0

def test_classify_margen():
    assert classify_margen(25) == "saludable"
    assert classify_margen(15) == "normal"
    assert classify_margen(7) == "precaución"
    assert classify_margen(3) == "crítico"

def test_classify_profit():
    assert classify_profit(100) == "positiva (ganancia)"
    assert classify_profit(-50) == "negativa (pérdida)"
    assert classify_profit(0) == "cero (equilibrio)"

# Tests for the API endpoint

def test_calculate_basic(client):
    data = {
        'income': 2000,
        'rent': 200,
        'utilities': 100,
        'insurance': 150,
        'salaries': 150,  # Total fixed: 600
        'variableCosts': 800,
        'variableType': 'fixed',
        'expenses': 150
    }
    response = client.post('/calculate', json=data)
    assert response.status_code == 200
    result = response.get_json()
    assert result['grossProfit'] == 1200  # 2000 - 800
    assert result['netProfit'] == 450     # 1200 - 600 - 150
    assert result['cashFlow'] == 450      # 2000 - 600 - 800 - 150
    assert abs(result['breakEven'] - 1000) < 0.01  # 600 / (1 - 800/2000) = 600 / 0.6 = 1000
    assert result['margin'] == 22.5  # 450/2000 * 100
    assert result['profitStatus'] == "positiva (ganancia)"
    assert result['marginStatus'] == "saludable"

def test_calculate_percentage_variable_costs(client):
    data = {
        'income': 2000,
        'rent': 200,
        'utilities': 100,
        'insurance': 150,
        'salaries': 150,  # Total fixed: 600
        'variableCosts': 40,  # 40% of income = 800
        'variableType': 'percentage',
        'expenses': 150
    }
    response = client.post('/calculate', json=data)
    assert response.status_code == 200
    result = response.get_json()
    assert result['variableCosts'] == 800  # 40% of 2000
    assert result['grossProfit'] == 1200  # 2000 - 800
    assert result['netProfit'] == 450     # 1200 - 600 - 150

def test_calculate_zero_income(client):
    data = {
        'income': 0,
        'rent': 100,
        'utilities': 0,
        'insurance': 0,
        'salaries': 0,  # Total fixed: 100
        'variableCosts': 50,
        'variableType': 'fixed',
        'expenses': 25
    }
    response = client.post('/calculate', json=data)
    assert response.status_code == 200
    result = response.get_json()
    assert result['breakEven'] == 'N/A'
    assert result['margin'] == 0