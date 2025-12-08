import PySimpleGUI as sg

layout = [
    [sg.Text("Hello, World!")],
    [sg.Button("Close")]
]

window = sg.Window("Demo Window", layout)

while True:
    event, values = window.read()
    if event in (sg.WINDOW_CLOSED, "Close"):
        break

window.close()
