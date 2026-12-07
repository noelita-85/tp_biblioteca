from django.db.models import Q
from biblioteca.models import Socio




class BuscarSocioService:

    @classmethod
    def ejecutar(cls, criterio=""):
        """Busca socios por ID exacto, DNI, nombre o apellido. Si no hay criterio, devuelve todos."""
        texto = cls.limpiar_texto(criterio)
        if not texto:
            return Socio.objects.all()

        # Si es numérico y tiene menos de 7 dígitos, busca exactamente por ID de socio
        if texto.isdigit() and len(texto) < 7:
            return Socio.objects.filter(id=int(texto))

        # Si es un número de 7 u 8 dígitos (un DNI), busca por DNI
        if texto.isdigit():
            return Socio.objects.filter(dni__icontains=texto)

        # Si es texto, busca por nombre o apellido
        return Socio.objects.filter(
            Q(nombre__icontains=texto) |
            Q(apellido__icontains=texto)
        )

    @staticmethod
    def limpiar_texto(texto):
        """Remueve espacios innecesarios del criterio de búsqueda."""
        return str(texto).strip() if texto else ""