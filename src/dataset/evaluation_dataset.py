from dataclasses import dataclass


@dataclass(frozen=True)
class Document:
    id: str
    text: str
    category: str


@dataclass(frozen=True)
class Query:
    id: str
    text: str
    relevant_document_ids: list[str]


def load_documents() -> list[Document]:
    return [
        Document(
            id="call_001",
            category="cliente_molesto",
            text="El cliente se mostró molesto porque mencionó que ya había llamado varias veces y nadie resolvía su problema."
        ),
        Document(
            id="call_002",
            category="venta_exitosa",
            text="El cliente aceptó contratar la tarjeta después de escuchar los beneficios y confirmó sus datos."
        ),
        Document(
            id="call_003",
            category="numero_equivocado",
            text="La persona indicó que ese número no pertenece al titular buscado y pidió no volver a recibir llamadas."
        ),
        Document(
            id="call_004",
            category="buzon_voz",
            text="La llamada fue contestada por buzón de voz y no hubo interacción con una persona real."
        ),
        Document(
            id="call_005",
            category="error_bot",
            text="El bot no se presentó correctamente, inició la conversación sin saludar ni explicar el motivo de la llamada."
        ),
        Document(
            id="call_006",
            category="cobro_duplicado",
            text="El cliente reportó que le hicieron dos cargos por el mismo producto y solicitó aclaración."
        ),
        Document(
            id="call_007",
            category="cliente_molesto",
            text="El usuario habló con tono elevado, dijo estar cansado del servicio y pidió hablar con un supervisor."
        ),
        Document(
            id="call_008",
            category="venta_exitosa",
            text="La persona aceptó la oferta, confirmó que entendía las condiciones y autorizó continuar con el proceso."
        ),
        Document(
            id="call_009",
            category="llamada_cortada",
            text="La llamada se interrumpió antes de completar la validación de identidad del cliente."
        ),
        Document(
            id="call_010",
            category="numero_equivocado",
            text="La persona dijo que no conoce al cliente solicitado y que probablemente se trata de un número equivocado."
        ),
        Document(
            id="call_011",
            category="acuerdo_pago",
            text="El cliente aceptó realizar el pago el próximo viernes y pidió que se registrara el acuerdo."
        ),
        Document(
            id="call_012",
            category="error_audio",
            text="La grabación tiene ruido constante y varias partes de la conversación no se entienden correctamente."
        ),
    ]


def load_queries() -> list[Query]:
    return [
        Query(
            id="query_001",
            text="llamadas donde el cliente está enojado o molesto",
            relevant_document_ids=["call_001", "call_007"]
        ),
        Query(
            id="query_002",
            text="llamadas donde el cliente acepta contratar o comprar",
            relevant_document_ids=["call_002", "call_008"]
        ),
        Query(
            id="query_003",
            text="casos donde el número telefónico no corresponde al cliente",
            relevant_document_ids=["call_003", "call_010"]
        ),
        Query(
            id="query_004",
            text="llamadas donde hubo buzón de voz",
            relevant_document_ids=["call_004"]
        ),
        Query(
            id="query_005",
            text="problemas donde el bot no se presentó correctamente",
            relevant_document_ids=["call_005"]
        ),
        Query(
            id="query_006",
            text="cliente reporta que le cobraron dos veces",
            relevant_document_ids=["call_006"]
        ),
        Query(
            id="query_007",
            text="llamadas que se cortaron antes de terminar",
            relevant_document_ids=["call_009"]
        ),
        Query(
            id="query_008",
            text="cliente promete pagar después o hace acuerdo de pago",
            relevant_document_ids=["call_011"]
        ),
    ]