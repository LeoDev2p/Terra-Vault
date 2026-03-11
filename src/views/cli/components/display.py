from rich.console import Console

console = Console()

class DisplayViews:

    @staticmethod
    def banner():
        console.print(
            r"""
            [bold cyan]                                                         
                                                                      
            ██████ ██████ █████▄  █████▄  ▄████▄     ▄█████ ██  ██ ███  ██ ▄█████ 
              ██   ██▄▄   ██▄▄██▄ ██▄▄██▄ ██▄▄██ ▄▄▄ ▀▀▀▄▄▄  ▀██▀  ██ ▀▄██ ██     
              ██   ██▄▄▄▄ ██   ██ ██   ██ ██  ██     █████▀   ██   ██   ██ ▀█████ 
                                                                      
                                                     [V0.1.0]     [By LeoDev2p]
            [bold white]

                        ###############################################
                        #          WELCOME TO TERRA-SYNC v0.1.0       #
                        #      [ Dataset Manager & Versioning ]       #
                        #---------------------------------------------#
                        #  System Status: PROTECTED BY IRON-LOG       #
                        ###############################################

            """,)

        
"""
[ SISTEMA INICIADO ]
Cargando Motores...
> Motor de Datos: TERRA-SYNC [OK]
> Escudo de Seguridad: IRON-LOG [OK]
"""

class BaseDisplay:
    @staticmethod
    def show_message(message: str):
        console.print(message, style="bold spring_green3")
    
    @staticmethod
    def show_error(message: str):
        console.print(message, style="bold indian_red")