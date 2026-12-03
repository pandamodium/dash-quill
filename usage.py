import dash_quill
from dash import Dash, callback, dcc, html, Input, Output, State

app = Dash(__name__)

quill_mods = [
    [{'header': [1, 2, 3, False]}, {'font': []}],
    [{'size': []}],
    ['bold', 'italic', 'underline', 'strike', 'blockquote'],
    [{'color': []}, {'background': []}],
    [{'align': []}],
    [{'list': 'ordered'}, {'list': 'bullet'}, {'indent': '-1'}, {'indent': '+1'}],
    ['link', 'image'],
    ['clean'],
]

app.layout = html.Div([
    html.H3('Full Toolbar Editor (snow theme)'),
    dash_quill.Quill(
        id='input',
        value='my-value-is different',
        maxLength=70,
        placeholder='Start writing...',
        modules={'toolbar': quill_mods, 'clipboard': {'matchVisual': False}},
    ),
    html.Div(id='output'),
    html.H3('No Toolbar Editor'),
    dash_quill.Quill(
        id='input2',
        value='my-value',
        maxLength=70,
        modules={'toolbar': False, 'clipboard': {'matchVisual': False}},
    ),
    html.Br(),
    html.H3('Synced Read-Only Editor'),
    dash_quill.Quill(
        id='input3',
        value='my-value',
        readOnly=True,
    ),
    html.Br(),
    html.H3('Bubble Theme Editor'),
    dash_quill.Quill(
        id='input4',
        value='Select text to see the bubble toolbar',
        theme='bubble',
        placeholder='Bubble editor...',
    ),
    html.Br(),
    dcc.Textarea(id='test-text', value='PLACEHOLDER'),
])


@callback(
    Output('output', 'children'),
    Input('input', 'value'),
    State('input', 'charCount'),
)
def display_output(value, char_count):
    return f'You have entered {value} and nochars is {char_count}'


@callback(
    Output('test-text', 'value'),
    Input('input', 'value'),
    State('input', 'charCount'),
)
def display_output2(value, char_count):
    return f'You have entered {value} and nochars is {char_count}'


@callback(
    Output('input3', 'value'),
    Input('input', 'value'),
    State('input', 'charCount'),
)
def display_output3(value, char_count):
    return f'You have entered {value} and nochars is {char_count}'


if __name__ == '__main__':
    app.run(debug=True)
