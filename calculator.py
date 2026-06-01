from nicegui import ui

calculation = ''

@ui.page('/')
def main_page():

    ui.query('body').style('background-color: black;')

    def add(value):
        global calculation
        calculation += value
        display.value = calculation

    def clear():
        global calculation
        calculation = ''
        display.value = ''

    def calculate():
        global calculation
        try:
            calculation = str(eval(calculation))
            display.value = calculation
        except Exception:
            display.value = 'Error'
            calculation = ''

    with ui.column().classes('w-full h-screen items-center justify-center'):

        with ui.card().classes('w-80 p-4 border-2'):

            ui.label('').classes('text-2xl font-bold')

            display = (
                ui.input()
                .props('readonly outlined')
                .classes(
                    'w-full text-right text-2xl border-2 rounded-lg p-2'
                )
            )

            with ui.grid(columns=4).classes('w-full'):

                ui.button('7', on_click=lambda: add('7'))
                ui.button('8', on_click=lambda: add('8'))
                ui.button('9', on_click=lambda: add('9'))
                ui.button('/', on_click=lambda: add('/'))

                ui.button('4', on_click=lambda: add('4'))
                ui.button('5', on_click=lambda: add('5'))
                ui.button('6', on_click=lambda: add('6'))
                ui.button('*', on_click=lambda: add('*'))

                ui.button('1', on_click=lambda: add('1'))
                ui.button('2', on_click=lambda: add('2'))
                ui.button('3', on_click=lambda: add('3'))
                ui.button('-', on_click=lambda: add('-'))

                ui.button('0', on_click=lambda: add('0'))
                ui.button('.', on_click=lambda: add('.'))
                ui.button('=', on_click=calculate)
                ui.button('+', on_click=lambda: add('+'))

            ui.button('Clear', on_click=clear).classes('w-full mt-2')

ui.run(on_air='<m59uXlbyxE1K28Y6>')
