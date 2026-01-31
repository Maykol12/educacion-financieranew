from app import create_app
from app.models import db, Concept, Case

app = create_app()

def seed_data():
    with app.app_context():
        db.create_all()
        
        # Seed Concepts
        if not Concept.query.first():
            concepts = [
                Concept(title="Costos Fijos", description="Gastos que no cambian sin importar el volumen de ventas (ej: alquiler, salarios fijos).", help_icon_id="costos-fijos"),
                Concept(title="Costos Variables", description="Gastos que varían según la producción o ventas (ej: materia prima, empaques).", help_icon_id="costos-variables"),
                Concept(title="Gastos Operativos", description="Gastos administrativos como publicidad, transporte, telefonía.", help_icon_id="gastos"),
                Concept(title="Utilidad Bruta", description="Ingresos menos costos variables. Indica eficiencia operativa.", help_icon_id="ingresos"),
                Concept(title="Utilidad Neta", description="Ganancia final después de todos los costos y gastos.", help_icon_id="ingresos"),
                Concept(title="Flujo de Caja", description="Dinero que entra y sale. Crucial para la liquidez del negocio.", help_icon_id="escenarios"),
                Concept(title="Punto de Equilibrio", description="Nivel de ventas donde no hay ganancia ni pérdida.", help_icon_id="escenarios"),
                Concept(title="Margen de Ganancia", description="Porcentaje de ganancia sobre ingresos. >20% saludable.", help_icon_id="escenarios")
            ]
            db.session.bulk_save_objects(concepts)
        
        # Add new concept if not exists
        if not Concept.query.filter_by(help_icon_id="saldo-inicial").first():
            new_concept = Concept(title="Saldo Inicial en Bancos", description="Dinero disponible en el banco al inicio del período de proyección. Es el saldo inicial para calcular el flujo de caja acumulado.", help_icon_id="saldo-inicial")
            db.session.add(new_concept)
        
        # Add additional concepts if they don't exist
        additional_concepts = [
            Concept(title="ROI (Retorno de Inversión)", description="Mide la eficiencia de una inversión. Calcula ganancia neta sobre costo de inversión.", help_icon_id="roi"),
            Concept(title="CAC (Costo de Adquisición de Cliente)", description="Costo total para adquirir un nuevo cliente, incluyendo marketing y ventas.", help_icon_id="cac"),
            Concept(title="LTV (Valor de Vida del Cliente)", description="Ingreso total esperado de un cliente durante toda su relación con la empresa.", help_icon_id="ltv"),
            Concept(title="Capital de Trabajo", description="Activos corrientes menos pasivos corrientes. Mide liquidez operativa.", help_icon_id="capital-trabajo"),
            Concept(title="Ratio de Liquidez", description="Capacidad de la empresa para pagar deudas a corto plazo. >1 es saludable.", help_icon_id="liquidez"),
            Concept(title="EBITDA", description="Ganancias antes de intereses, impuestos, depreciación y amortización.", help_icon_id="ebitda"),
            Concept(title="Apalancamiento Financiero", description="Uso de deuda para financiar activos. Alto apalancamiento aumenta riesgo.", help_icon_id="apalancamiento"),
            Concept(title="Gestión de Inventario", description="Control de existencias para optimizar costos y satisfacer demanda.", help_icon_id="inventario"),
            Concept(title="Depreciación", description="Reducción gradual del valor de activos fijos a lo largo del tiempo.", help_icon_id="depreciacion"),
            Concept(title="Amortización", description="Pago gradual de deudas o distribución de costos intangibles.", help_icon_id="amortizacion"),
            Concept(title="Margen de Contribución", description="Utilidad bruta sobre ventas. Indica cuánto contribuye cada venta a cubrir costos fijos.", help_icon_id="margen-contribucion"),
            Concept(title="Cash Flow Operativo", description="Flujo de caja generado por las operaciones principales del negocio.", help_icon_id="cashflow-op"),
            Concept(title="Deuda sobre Patrimonio", description="Relación entre deuda total y capital propio. Mide solvencia.", help_icon_id="deuda-patrimonio"),
            Concept(title="Rotación de Inventario", description="Cuántas veces se vende y repone el inventario en un período.", help_icon_id="rotacion-inventario"),
            Concept(title="Días de Cobro", description="Tiempo promedio que tarda la empresa en cobrar sus cuentas por cobrar.", help_icon_id="dias-cobro")
        ]
        
        for concept in additional_concepts:
            if not Concept.query.filter_by(help_icon_id=concept.help_icon_id).first():
                db.session.add(concept)
        
        # Seed Cases
        if not Case.query.first():
            cases = [
                Case(
                    title="Los costos de materia prima suben 20%",
                    description="Esta situación reduce tu utilidad bruta significativamente. ¿Qué harías?",
                    option_a="Subir precios 15%",
                    option_b="Buscar nuevos proveedores",
                    feedback_a="Subir precios puede compensar el costo, pero cuidado con perder clientes.",
                    feedback_b="Buscar nuevos proveedores es ideal para mantener márgenes sin afectar al cliente."
                ),
                Case(
                    title="Ventas caen 30% por temporada baja",
                    description="Tus costos fijos siguen ahí, pero entra menos dinero. ¿Cuál es el plan?",
                    option_a="Reducir costos variables",
                    option_b="Lanzar promoción '2x1'",
                    feedback_a="Reducir variables ayuda, pero recuerda que ya son bajos si vendes poco.",
                    feedback_b="Las promociones pueden reactivar el flujo, pero vigila no vender a pérdida."
                ),
                Case(
                    title="Flujo de caja negativo al final del mes",
                    description="No tienes suficiente dinero en efectivo para pagar todas las facturas mañana.",
                    option_a="Pedir préstamo inmediato",
                    option_b="Negociar pago con proveedores",
                    feedback_a="Un préstamo resuelve hoy, pero genera una deuda con intereses mañana.",
                    feedback_b="Negociar plazos es una práctica común que no genera deuda financiera directa."
                )
            ]
            db.session.bulk_save_objects(cases)
        
        db.session.commit()
        print("Base de datos inicializada y poblada con éxito.")

if __name__ == '__main__':
    seed_data()
