from models.interfaces import IMostrable
from services.badge_service import BadgeService


class MarbetePolicial(IMostrable):
    def __init__(self, codigo):
        self.__codigo = codigo

    def get_codigo(self):
        return self.__codigo

    def mostrar_info_basica(self):
        print(f"Marbete: {self.__codigo}")

    def get_reportes(self):
        return BadgeService.get_reports_by_badge(self.__codigo)

