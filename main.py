import os
import sys
from pathlib import Path


def configurar_qt():
    # Evita mezclar plugins heredados de otro entorno como Anaconda.
    os.environ.pop("QT_QPA_PLATFORM_PLUGIN_PATH", None)
    os.environ.pop("QT_PLUGIN_PATH", None)

    try:
        import PyQt5
    except ImportError:
        return

    ruta_plugins = Path(PyQt5.__file__).resolve().parent / "Qt5" / "plugins"
    ruta_platforms = ruta_plugins / "platforms"

    if ruta_platforms.exists():
        os.environ["QT_QPA_PLATFORM_PLUGIN_PATH"] = str(ruta_platforms)

    if ruta_plugins.exists():
        os.environ["QT_PLUGIN_PATH"] = str(ruta_plugins)


configurar_qt()

from PyQt5.QtWidgets import QApplication
from load.load_menu_principal import VentanaMenuPrincipal

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaMenuPrincipal()
    ventana.show()
    sys.exit(app.exec_())
