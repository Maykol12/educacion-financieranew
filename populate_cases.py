from app import create_app
from app.models import db, Case

app = create_app()

def seed_cases():
    with app.app_context():
        db.create_all()

        # Check if cases already exist
        if Case.query.count() >= 100:
            print("Ya hay 100 o más casos en la base de datos.")
            return

        # Generate diverse financial cases for young entrepreneurs
        cases_data = [
            # Finanzas Iniciales (1-10)
            Case(
                title="Presupuesto inicial limitado",
                description="Tienes $5,000 para iniciar tu negocio de delivery de comida. ¿Cómo los distribuyes?",
                option_a="Comprar una moto nueva y equipo completo",
                option_b="Alquilar moto y empezar con equipo básico",
                feedback_a="Comprar todo nuevo es costoso y bloquea capital. Mejor empezar pequeño.",
                feedback_b="**Opción recomendada:** Alquilar permite probar el mercado sin gran inversión inicial."
            ),
            Case(
                title="Primera inversión publicitaria",
                description="Quieres promocionar tu app de fitness en redes sociales con $500.",
                option_a="Comprar anuncios pagados en Facebook",
                option_b="Crear contenido orgánico y colaborar con influencers locales",
                feedback_a="Anuncios pagados pueden dar resultados rápidos pero son caros a largo plazo.",
                feedback_b="**Opción recomendada:** Contenido orgánico construye comunidad sostenible."
            ),
            Case(
                title="Financiamiento inicial",
                description="Necesitas $10,000 para tu tienda online. ¿Qué opción eliges?",
                option_a="Pedir préstamo a familiares",
                option_b="Buscar inversionistas ángeles",
                feedback_a="Préstamos familiares pueden crear tensiones personales.",
                feedback_b="**Opción recomendada:** Inversionistas aportan capital y mentoría."
            ),
            Case(
                title="Separar finanzas personales y de negocio",
                description="Estás usando tu tarjeta personal para gastos del negocio.",
                option_a="Continuar mezclando cuentas",
                option_b="Abrir cuenta bancaria separada para el negocio",
                feedback_a="Mezclar dificulta seguimiento y puede causar problemas fiscales.",
                feedback_b="**Opción recomendada:** Separar facilita gestión financiera y cumplimiento."
            ),
            Case(
                title="Primer empleado",
                description="Tu startup de desarrollo web crece y necesitas contratar.",
                option_a="Contratar desarrollador senior caro",
                option_b="Empezar con freelancer o junior",
                feedback_a="Senior es costoso y puede no adaptarse a tu cultura startup.",
                feedback_b="**Opción recomendada:** Freelancers permiten flexibilidad y menor riesgo."
            ),

            # Marketing Digital (11-20)
            Case(
                title="Presencia en redes sociales",
                description="Tu marca de ropa sostenible tiene pocos seguidores.",
                option_a="Comprar seguidores falsos",
                option_b="Crear contenido auténtico y colaborar con micro-influencers",
                feedback_a="Seguidores falsos dañan credibilidad cuando se descubre.",
                feedback_b="**Opción recomendada:** Contenido auténtico construye lealtad real."
            ),
            Case(
                title="Email marketing inicial",
                description="Tienes 200 emails de potenciales clientes.",
                option_a="Enviar promociones agresivas diariamente",
                option_b="Crear newsletter mensual con valor",
                feedback_a="Spam puede causar desuscripciones masivas.",
                feedback_b="**Opción recomendada:** Contenido valioso mantiene engagement."
            ),
            Case(
                title="Colaboración con influencers",
                description="Un influencer local ofrece promocionar tu producto.",
                option_a="Pagar tarifa completa",
                option_b="Proponer intercambio de productos",
                feedback_a="Pago garantiza promoción pero aumenta costos.",
                feedback_b="**Opción recomendada:** Intercambio reduce costos iniciales."
            ),
            Case(
                title="Contenido para blog",
                description="Quieres posicionar tu consultoría en SEO.",
                option_a="Copiar contenido de competidores",
                option_b="Crear contenido original basado en experiencia",
                feedback_a="Copiar puede llevar a problemas de derechos de autor.",
                feedback_b="**Opción recomendada:** Contenido original establece autoridad."
            ),
            Case(
                title="Análisis de competencia",
                description="Entras a un mercado saturado de apps de delivery.",
                option_a="Copiar exactamente lo que hacen los líderes",
                option_b="Identificar nicho específico y diferenciarte",
                feedback_a="Copiar no crea ventaja competitiva.",
                feedback_b="**Opción recomendada:** Nicho permite destacar en mercado saturado."
            ),

            # Gestión de Tiempo y Productividad (21-30)
            Case(
                title="Múltiples proyectos simultáneos",
                description="Tienes 3 clientes activos y una idea nueva de negocio.",
                option_a="Trabajar en todo al mismo tiempo",
                option_b="Priorizar y delegar tareas",
                feedback_a="Multitasking reduce calidad y aumenta burnout.",
                feedback_b="**Opción recomendada:** Priorizar permite entregar mejor trabajo."
            ),
            Case(
                title="Reuniones improductivas",
                description="Pasas horas en reuniones que no llevan a decisiones.",
                option_a="Continuar asistiendo a todas",
                option_b="Establecer agenda clara y límite de tiempo",
                feedback_a="Reuniones sin foco desperdician tiempo valioso.",
                feedback_b="**Opción recomendada:** Agenda estructurada mejora eficiencia."
            ),
            Case(
                title="Aprendizaje continuo",
                description="La tecnología evoluciona rápido en tu campo.",
                option_a="Esperar cursos gratuitos online",
                option_b="Invertir en cursos pagos especializados",
                feedback_a="Esperar puede hacerte perder oportunidades.",
                feedback_b="**Opción recomendada:** Inversión en conocimiento acelera crecimiento."
            ),
            Case(
                title="Trabajo remoto vs oficina",
                description="Tu equipo está distribuido geográficamente.",
                option_a="Insistir en oficina física",
                option_b="Adoptar modelo híbrido flexible",
                feedback_a="Oficina limita talento disponible.",
                feedback_b="**Opción recomendada:** Híbrido permite mejor work-life balance."
            ),
            Case(
                title="Automatización de tareas",
                description="Pasas horas en tareas repetitivas administrativas.",
                option_a="Continuar haciéndolo manualmente",
                option_b="Buscar herramientas de automatización",
                feedback_a="Manual limita escalabilidad.",
                feedback_b="**Opción recomendada:** Automatización libera tiempo para tareas estratégicas."
            ),

            # Networking y Relaciones (31-40)
            Case(
                title="Networking en eventos",
                description="Asistes a un evento de emprendimiento con 200 personas.",
                option_a="Hablar con todos superficialmente",
                option_b="Conectar profundamente con 5-10 personas relevantes",
                feedback_a="Superficial no construye relaciones duraderas.",
                feedback_b="**Opción recomendada:** Conexiones profundas crean valor mutuo."
            ),
            Case(
                title="Mentoría para emprendedores",
                description="Quieres aprender de emprendedores exitosos.",
                option_a="Enviar emails genéricos pidiendo consejos",
                option_b="Ofrecer valor primero (ayuda, colaboración)",
                feedback_a="Pedir sin dar crea desbalance.",
                feedback_b="**Opción recomendada:** Dar primero construye confianza."
            ),
            Case(
                title="Colaboraciones con otros negocios",
                description="Una tienda complementaria propone alianza.",
                option_a="Rechazar para evitar competencia",
                option_b="Explorar oportunidades de cross-promotion",
                feedback_a="Rechazar limita crecimiento conjunto.",
                feedback_b="**Opción recomendada:** Alianzas pueden expandir alcance."
            ),
            Case(
                title="Feedback de clientes",
                description="Un cliente da crítica constructiva.",
                option_a="Defenderte y explicar limitaciones",
                option_b="Agradecer y usar para mejorar",
                feedback_a="Defensa crea conflicto innecesario.",
                feedback_b="**Opción recomendada:** Feedback es oportunidad de mejora."
            ),
            Case(
                title="Referencias y recomendaciones",
                description="Un cliente satisfecho ofrece dar referencia.",
                option_a="No pedir nada formal",
                option_b="Solicitar testimonial escrito",
                feedback_a="Informal no se puede usar en marketing.",
                feedback_b="**Opción recomendada:** Testimonial formal valida tu trabajo."
            ),

            # Escalabilidad y Crecimiento (41-50)
            Case(
                title="Primer producto adicional",
                description="Tu producto principal vende bien, quieres expandir.",
                option_a="Crear productos relacionados inmediatamente",
                option_b="Validar demanda antes de invertir",
                feedback_a="Sin validación arriesgas recursos en productos no deseados.",
                feedback_b="**Opción recomendada:** Validación reduce riesgo de fracaso."
            ),
            Case(
                title="Contratar primer equipo",
                description="Tienes suficiente trabajo para 3 personas.",
                option_a="Contratar amigos sin experiencia",
                option_b="Buscar talento calificado aunque cueste más",
                feedback_a="Amigos pueden no tener skills necesarias.",
                feedback_b="**Opción recomendada:** Talento calificado asegura calidad."
            ),
            Case(
                title="Internacionalización",
                description="Tu producto tiene tracción local, quieres expandir.",
                option_a="Traducir website y vender global",
                option_b="Estudiar mercado objetivo primero",
                feedback_a="Sin investigación cultural puedes fallar.",
                feedback_b="**Opción recomendada:** Investigación previene errores costosos."
            ),
            Case(
                title="Financiamiento serie A",
                description="Tu startup tiene 1000 usuarios activos.",
                option_a="Buscar inversión de $500k inmediatamente",
                option_b="Crecer orgánicamente primero",
                feedback_a="Inversión diluye propiedad prematuramente.",
                feedback_b="**Opción recomendada:** Crecimiento orgánico valida modelo antes de diluir."
            ),
            Case(
                title="Pivote de producto",
                description="Tu producto no despega como esperabas.",
                option_a="Insistir y promocionar más",
                option_b="Escuchar feedback y ajustar dirección",
                feedback_a="Insistir en fracaso es desperdicio de recursos.",
                feedback_b="**Opción recomendada:** Pivote basado en data mejora chances de éxito."
            ),

            # Riesgos y Sostenibilidad (51-60)
            Case(
                title="Protección de propiedad intelectual",
                description="Desarrollaste una app única.",
                option_a="No registrar nada, es costoso",
                option_b="Registrar marca y posibles patentes",
                feedback_a="Sin protección puedes perder ventaja competitiva.",
                feedback_b="**Opción recomendada:** Protección legal salvaguarda innovación."
            ),
            Case(
                title="Seguros para el negocio",
                description="Tu taller de reparaciones tiene equipos valiosos.",
                option_a="No asegurar para ahorrar costos",
                option_b="Contratar seguro básico",
                feedback_a="Sin seguro una pérdida puede acabar el negocio.",
                feedback_b="**Opción recomendada:** Seguro protege contra imprevistos."
            ),
            Case(
                title="Sostenibilidad ambiental",
                description="Clientes preguntan por prácticas ecológicas.",
                option_a="Ignorar, es moda pasajera",
                option_b="Implementar cambios graduales",
                feedback_a="Ignorar puede perder clientes conscientes.",
                feedback_b="**Opción recomendada:** Sostenibilidad atrae mercado creciente."
            ),
            Case(
                title="Ciberseguridad básica",
                description="Tu negocio maneja datos de clientes.",
                option_a="Usar contraseñas simples",
                option_b="Implementar autenticación de dos factores",
                feedback_a="Contraseñas débiles facilitan hacks.",
                feedback_b="**Opción recomendada:** Seguridad básica protege información sensible."
            ),
            Case(
                title="Diversificación de ingresos",
                description="Dependes 100% de un cliente grande.",
                option_a="Continuar, pagan bien",
                option_b="Buscar más clientes pequeños",
                feedback_a="Dependencia crea riesgo si se van.",
                feedback_b="**Opción recomendada:** Diversificación reduce vulnerabilidad."
            ),

            # Bienestar Personal (61-70)
            Case(
                title="Work-life balance",
                description="Trabajas 80 horas semanales en tu startup.",
                option_a="Continuar, es temporal",
                option_b="Establecer límites y delegar",
                feedback_a="Burnout afecta creatividad y salud.",
                feedback_b="**Opción recomendada:** Balance sostenible permite rendimiento a largo plazo."
            ),
            Case(
                title="Salud mental",
                description="Sientes estrés constante por el negocio.",
                option_a="Ignorarlo, es normal en emprendimiento",
                option_b="Buscar apoyo profesional",
                feedback_a="Ignorar puede llevar a problemas mayores.",
                feedback_b="**Opción recomendada:** Apoyo profesional mejora bienestar y decisión."
            ),
            Case(
                title="Finanzas personales",
                description="No has ahorrado nada personal en 2 años.",
                option_a="Continuar invirtiendo todo en el negocio",
                option_b="Separar porcentaje para ahorro personal",
                feedback_a="Sin red de seguridad personal es riesgoso.",
                feedback_b="**Opción recomendada:** Ahorro personal proporciona estabilidad."
            ),
            Case(
                title="Familia y emprendimiento",
                description="Tu pareja se queja de que no pasas tiempo juntos.",
                option_a="Priorizar negocio sobre familia",
                option_b="Comunicar y encontrar balance",
                feedback_a="Negligencia familiar afecta motivación.",
                feedback_b="**Opción recomendada:** Balance familiar fortalece emprendimiento."
            ),
            Case(
                title="Celebrar logros pequeños",
                description="Alcanzaste primera venta pero sigues enfocado en metas grandes.",
                option_a="Ignorar, hay mucho por hacer",
                option_b="Celebrar y reconocer progreso",
                feedback_a="Sin celebración pierdes motivación.",
                feedback_b="**Opción recomendada:** Celebrar mantiene momentum positivo."
            ),

            # Innovación y Tecnología (71-80)
            Case(
                title="Adopción de nuevas tecnologías",
                description="IA puede automatizar parte de tu proceso.",
                option_a="Esperar que sea más barato",
                option_b="Experimentar con versión gratuita/básica",
                feedback_a="Esperar pierdes ventaja competitiva.",
                feedback_b="**Opción recomendada:** Experimentar permite aprender sin gran riesgo."
            ),
            Case(
                title="Desarrollo de app móvil",
                description="Quieres app para tu servicio.",
                option_a="Contratar agencia cara",
                option_b="Aprender desarrollo básico o usar no-code",
                feedback_a="Costoso y puede no adaptarse a cambios.",
                feedback_b="**Opción recomendada:** No-code permite iterar rápido y económico."
            ),
            Case(
                title="Big data para decisiones",
                description="Tienes datos de clientes pero no los analizas.",
                option_a="Continuar con intuición",
                option_b="Implementar herramientas básicas de analytics",
                feedback_a="Intuición falla en escalabilidad.",
                feedback_b="**Opción recomendada:** Data guía decisiones objetivas."
            ),
            Case(
                title="Blockchain en tu negocio",
                description="Consideras usar blockchain para transparencia.",
                option_a="Implementar sin entender completamente",
                option_b="Educarte primero y pilotear",
                feedback_a="Sin entendimiento puedes implementar mal.",
                feedback_b="**Opción recomendada:** Educación previene errores costosos."
            ),
            Case(
                title="Realidad aumentada",
                description="RA puede mejorar experiencia de producto.",
                option_a="Ignorar, es complejo",
                option_b="Empezar con prototipo simple",
                feedback_a="Ignorar pierdes innovación.",
                feedback_b="**Opción recomendada:** Prototipo permite validar viabilidad."
            ),

            # Mercado y Competencia (81-90)
            Case(
                title="Precio vs calidad",
                description="Competidores ofrecen productos más baratos.",
                option_a="Igualar precios bajando calidad",
                option_b="Mantener calidad y diferenciar valor",
                feedback_a="Bajar calidad daña reputación.",
                feedback_b="**Opción recomendada:** Valor percibido justifica precios premium."
            ),
            Case(
                title="Entrada de competidores",
                description="Nuevo competidor copia tu modelo.",
                option_a="Demandar legalmente",
                option_b="Innovar y mejorar oferta",
                feedback_a="Legal es costoso y lento.",
                feedback_b="**Opción recomendada:** Innovación crea ventaja sostenible."
            ),
            Case(
                title="Tendencias del mercado",
                description="TikTok se vuelve popular para tu público.",
                option_a="Ignorar, me enfoco en Instagram",
                option_b="Experimentar con TikTok",
                feedback_a="Ignorar pierdes alcance.",
                feedback_b="**Opción recomendada:** Adaptarse a tendencias mantiene relevancia."
            ),
            Case(
                title="Globalización",
                description="Tu producto puede vender internacionalmente.",
                option_a="Vender solo local por simplicidad",
                option_b="Investigar mercados internacionales",
                feedback_a="Local limita crecimiento.",
                feedback_b="**Opción recomendada:** Internacional expande oportunidades."
            ),
            Case(
                title="Economía compartida",
                description="Uber modela afecta tu servicio de transporte.",
                option_a="Competir directamente",
                option_b="Aliarte o diferenciarte",
                feedback_a="Competir con gigantes es difícil.",
                feedback_b="**Opción recomendada:** Diferenciación encuentra nicho."
            ),

            # Ética y Responsabilidad Social (91-100)
            Case(
                title="Transparencia con clientes",
                description="Un error en producto afectó a clientes.",
                option_a="Ocultar el problema",
                option_b="Comunicar abiertamente y compensar",
                feedback_a="Ocultar daña confianza cuando se descubre.",
                feedback_b="**Opción recomendada:** Transparencia construye lealtad."
            ),
            Case(
                title="Empleados jóvenes",
                description="Tu equipo tiene millennials y Gen Z.",
                option_a="Imponer reglas tradicionales",
                option_b="Adaptar cultura a nuevas generaciones",
                feedback_a="Reglas rígidas causan rotación.",
                feedback_b="**Opción recomendada:** Adaptación mejora retención."
            ),
            Case(
                title="Impacto social",
                description="Quieres que tu negocio tenga propósito.",
                option_a="Agregar causa social como marketing",
                option_b="Integrar propósito en modelo de negocio",
                feedback_a="Marketing verde sin sustancia es detectable.",
                feedback_b="**Opción recomendada:** Propósito genuino atrae talento y clientes."
            ),
            Case(
                title="Diversidad e inclusión",
                description="Tu equipo es homogéneo.",
                option_a="Continuar contratando similar",
                option_b="Implementar prácticas inclusivas",
                feedback_a="Homogéneo limita perspectivas.",
                feedback_b="**Opción recomendada:** Diversidad mejora innovación."
            ),
            Case(
                title="Salida del emprendimiento",
                description="Después de 3 años, estás quemado.",
                option_a="Vender negocio inmediatamente",
                option_b="Planificar transición gradual",
                feedback_a="Venta apresurada puede undervaluar.",
                feedback_b="**Opción recomendada:** Transición permite maximizar valor."
            )
        ]

        # Add cases in batches to avoid memory issues
        for i in range(0, len(cases_data), 50):
            batch = cases_data[i:i+50]
            db.session.bulk_save_objects(batch)
            db.session.commit()
            print(f"Agregados {min(i+50, len(cases_data))} casos...")

        total_cases = Case.query.count()
        print(f"Base de datos poblada con {total_cases} casos exitosamente.")

if __name__ == '__main__':
    seed_cases()