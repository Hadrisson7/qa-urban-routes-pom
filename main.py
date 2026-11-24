import helpers
import data

class TestUrbanRoutes:
    @classmethod
    def setup_class(cls):
        if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            print("Conectado al servidor de Urban Routes")
        else:
            print("No se puede conectar a Urban Routes, verifica que el servidor esté encendido.")

    def test_order_2_ice_creams(self):
        for i in range(2):
            # Agregar en S9
            pass
 