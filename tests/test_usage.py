from dash import Dash, Input, Output, State, callback, html
from dash.testing.application_runners import import_app
from selenium.webdriver.common.keys import Keys

import dash_quill


def test_render_usage_app(dash_duo):
    """Render usage.py, edit the Quill editor, and verify callbacks & synced editors."""
    app = import_app('usage')
    dash_duo.start_server(app)

    editor = dash_duo.wait_for_element('#input .ql-editor')
    assert 'my-value-is different' in editor.text

    # Toolbar should be present on #input, absent on #input2
    dash_duo.wait_for_element('#input .ql-toolbar')
    assert len(dash_duo.find_elements('#input2 .ql-toolbar')) == 0

    # #input3 is read-only (contenteditable="false")
    readonly_editor = dash_duo.wait_for_element('#input3 .ql-editor')
    assert readonly_editor.get_attribute('contenteditable') == 'false'

    # #input4 uses bubble theme
    dash_duo.wait_for_element('#input4 .ql-bubble')

    # Clear #input and type new text
    editor.click()
    editor.send_keys(Keys.CONTROL, 'a')
    editor.send_keys(Keys.BACKSPACE)
    editor.send_keys('Hello dash')

    dash_duo.wait_for_text_to_equal(
        '#output',
        'You have entered <p>Hello dash</p> and nochars is 10',
    )

    # Synced editor #input3 renders the pushed HTML as rich text
    dash_duo.wait_for_contains_text('#input3 .ql-editor', 'Hello dash')
    dash_duo.wait_for_contains_text('#input3 .ql-editor', 'and nochars is 10')

    assert dash_duo.get_logs() == [], f'Unexpected browser console errors: {dash_duo.get_logs()}'


def test_props_and_formatting(dash_duo):
    """Verify placeholder, readOnly toggle, theme, maxLength, color/align formats, and paste responsiveness."""
    app = Dash(__name__)
    app.layout = html.Div([
        dash_quill.Quill(
            id='editor',
            value='',
            placeholder='Write something here...',
            readOnly=False,
            theme='snow',
            maxLength=20,
            modules={
                'toolbar': [
                    ['bold', 'italic'],
                    [{'color': []}, {'background': []}],
                    [{'align': []}],
                    [{'list': 'ordered'}, {'list': 'bullet'}],
                ]
            },
        ),
        html.Button('Toggle ReadOnly', id='toggle-ro', n_clicks=0),
        html.Button('Push HTML', id='push-html', n_clicks=0),
        html.Div(id='val-out'),
        html.Div(id='count-out'),
    ])

    @app.callback(
        Output('editor', 'readOnly'),
        Input('toggle-ro', 'n_clicks'),
        State('editor', 'readOnly'),
        prevent_initial_call=True,
    )
    def toggle_ro(_n, current):
        return not current

    @app.callback(
        Output('editor', 'value'),
        Input('push-html', 'n_clicks'),
        prevent_initial_call=True,
    )
    def push_html(_n):
        return '<p style="color: rgb(230, 0, 0);" class="ql-align-center"><strong>Red</strong></p>'

    @app.callback(
        Output('val-out', 'children'),
        Output('count-out', 'children'),
        Input('editor', 'value'),
        Input('editor', 'charCount'),
    )
    def show_state(val, count):
        return str(val), str(count)

    dash_duo.start_server(app)

    editor = dash_duo.wait_for_element('#editor .ql-editor')
    assert editor.get_attribute('data-placeholder') == 'Write something here...'
    assert editor.get_attribute('contenteditable') == 'true'

    # Type more than maxLength (20 chars) and ensure it clamps cleanly without freezing
    editor.click()
    editor.send_keys('12345678901234567890EXTRA')
    dash_duo.wait_for_text_to_equal('#count-out', '20')
    dash_duo.wait_for_text_to_equal('#val-out', '<p>12345678901234567890</p>')

    # Editor must remain responsive after hitting maxLength: backspace & type works
    editor.send_keys(Keys.BACKSPACE)
    editor.send_keys(Keys.BACKSPACE)
    editor.send_keys('OK')
    dash_duo.wait_for_text_to_equal('#val-out', '<p>123456789012345678OK</p>')

    # Apply bold + align formatting via toolbar (verifies formats are not overly restricted)
    editor.send_keys(Keys.CONTROL, 'a')
    dash_duo.find_element('#editor button.ql-bold').click()
    dash_duo.wait_for_text_to_equal(
        '#val-out',
        '<p><strong>123456789012345678OK</strong></p>',
    )

    # Toggle readOnly dynamically via Dash callback
    dash_duo.find_element('#toggle-ro').click()
    dash_duo.wait_for_element('#editor .ql-editor[contenteditable="false"]')

    # Toggle back to editable
    dash_duo.find_element('#toggle-ro').click()
    dash_duo.wait_for_element('#editor .ql-editor[contenteditable="true"]')

    # Push rich HTML (including color & align) from Dash callback
    dash_duo.find_element('#push-html').click()
    dash_duo.wait_for_text_to_equal('#count-out', '3')
    assert 'Red' in editor.text

    assert dash_duo.get_logs() == [], f'Unexpected browser console errors: {dash_duo.get_logs()}'


def test_paste_rich_text_remains_responsive(dash_duo):
    """Verify pasting rich HTML text works and editor remains responsive (Issue #6)."""
    app = Dash(__name__)
    app.layout = html.Div([
        dash_quill.Quill(id='paste-editor', value=''),
        html.Div(id='paste-out'),
        html.Div(id='paste-count'),
    ])

    @app.callback(
        Output('paste-out', 'children'),
        Output('paste-count', 'children'),
        Input('paste-editor', 'value'),
        Input('paste-editor', 'charCount'),
    )
    def update(val, count):
        return str(val), str(count)

    dash_duo.start_server(app)

    editor = dash_duo.wait_for_element('#paste-editor .ql-editor')
    editor.click()

    # Simulate pasting > 140 chars of rich HTML (previously froze the editor due to default maxLength=140)
    long_text = 'Rich pasted content ' * 10
    dash_duo.driver.execute_script(
        """
        const el = document.querySelector('#paste-editor .ql-editor');
        const dt = new DataTransfer();
        dt.setData('text/html', '<p><strong>' + arguments[0] + '</strong></p>');
        dt.setData('text/plain', arguments[0]);
        el.dispatchEvent(new ClipboardEvent('paste', { clipboardData: dt, bubbles: true, cancelable: true }));
        """,
        long_text,
    )

    # Wait for pasted text to propagate, then type additional characters
    dash_duo.wait_for_contains_text('#paste-out', 'Rich pasted content')
    editor.send_keys(Keys.END)
    editor.send_keys(' TAIL')
    dash_duo.wait_for_contains_text('#paste-out', 'TAIL')

    assert dash_duo.get_logs() == [], f'Unexpected browser console errors: {dash_duo.get_logs()}'


def test_legacy_bullet_format_compatibility(dash_duo):
    """Verify passing legacy Quill 1 'bullet' format does not break Quill 2."""
    app = Dash(__name__)
    app.layout = html.Div([
        dash_quill.Quill(
            id='compat-editor',
            value='<p>Legacy formats</p>',
            formats=['bold', 'italic', 'list', 'bullet'],
        ),
    ])

    dash_duo.start_server(app)

    editor = dash_duo.wait_for_element('#compat-editor .ql-editor')
    assert 'Legacy formats' in editor.text
    assert dash_duo.get_logs() == [], f'Unexpected browser console errors: {dash_duo.get_logs()}'
