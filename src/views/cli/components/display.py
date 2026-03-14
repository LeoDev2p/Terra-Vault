from rich.console import Console
from src.utils.helpers import ViewHelper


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
    
    @staticmethod
    def show_table(data, headers=None, title="Results"):
        """Displays a professional dynamic table using Rich for coloring."""
        if not data:
            console.print(f"\n[bold orange3]⚠ No {title} available[/bold orange3]\n")
            return

        if not isinstance(data, list):
            data = [data]

        first_item = data[0]

        # --- 1. DETERMINAR HEADERS Y FILAS ---
        if isinstance(first_item, dict):
            if headers is None:
                headers = list(first_item.keys())
            rows = [[str(item.get(h, "")) for h in headers] for item in data]
        elif isinstance(first_item, (list, tuple)):
            if headers is None:
                headers = [f"Col {i + 1}" for i in range(len(first_item))]
            rows = [[str(val) for val in item] for item in data]
        else:
            if headers is None:
                headers = ["Value"]
            rows = [[str(item)] for item in data]

        # --- 2. CÁLCULO DE ANCHOS ---
        terminal_width = console.width
        try:
            len_data = ViewHelper.length_text_collection(rows)
            len_headers = ViewHelper.length_text_collection(headers)
            length_finally = [max(d, h) for d, h in zip(len_data, len_headers)]
        except:
            length_finally = []
            for i, h in enumerate(headers):
                col_widths = [len(str(row[i])) for row in rows]
                length_finally.append(max(len(str(h)), max(col_widths if col_widths else [0])))

        # Limitar ancho total a la terminal y distribuir espacio extra a la última columna
        sum_length = sum(length_finally) + (len(headers) * 3) + 1
        if sum_length > terminal_width:
            # reducir la última columna para que quepa
            overflow = sum_length - terminal_width
            length_finally[-1] = max(10, length_finally[-1] - overflow)
            sum_length = terminal_width

        border_c = "[grey50]"
        reset_c = "[/grey50]"

        # --- 3. RENDERIZADO ---

        # Título
        console.print(
            f"[bold white italic]{title.upper():^{sum_length - 4}}[/bold white italic]"
        )
        console.print(f"{border_c}+" + "-" * (sum_length - 2) + f"+{reset_c}")

        # Headers
        h_content = []
        for h, length in zip(headers, length_finally):
            h_content.append(f"[bold sky_blue3]{str(h):^{length}}[/bold sky_blue3]")

        header_row = f"{border_c}|{reset_c} " + f" {border_c}|{reset_c} ".join(h_content) + f" {border_c}|{reset_c}"
        console.print(header_row)
        console.print(f"{border_c}+" + "-" * (sum_length - 2) + f"+{reset_c}")

        # --- 4. FILAS CON WRAP MANUAL ---
        for row in rows:
            # partir cada celda en líneas según su ancho calculado
            cells_lines = []
            for i, (val, length) in enumerate(zip(row, length_finally)):
                lineas = [val[j:j+length] for j in range(0, len(val), length)] if val else [""]
                cells_lines.append(lineas)

            # cantidad de líneas que necesita esta fila
            max_lines = max(len(lines) for lines in cells_lines)

            # rellenar celdas con menos líneas con espacios vacíos
            for cell in cells_lines:
                while len(cell) < max_lines:
                    cell.append("")

            # renderizar línea por línea
            for line_idx in range(max_lines):
                row_content = []
                for i, (lines, length) in enumerate(zip(cells_lines, length_finally)):
                    val = lines[line_idx]
                    clean_val = val.strip().lower()

                    if i == 0:
                        color = "cyan"
                    elif clean_val == "admin":
                        color = "bold spring_green3"
                    elif clean_val == "user":
                        color = "grey70"
                    elif "@" in clean_val:
                        color = "bright_blue"
                    else:
                        color = "white"

                    row_content.append(f"[{color}]{val:^{length}}[/{color}]")

                row_str = f"{border_c}|{reset_c} " + f" {border_c}|{reset_c} ".join(row_content) + f" {border_c}|{reset_c}"
                console.print(row_str)

        # Línea final
        console.print(f"{border_c}+" + "-" * (sum_length - 2) + f"+{reset_c}")





        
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