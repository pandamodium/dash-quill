# Dash Quill

A rich text editor component for Dash applications, powered by [Quill 2](https://quilljs.com/). Built for Dash 3/4 and React 18/19, it brings modern WYSIWYG rich text editing directly into your Dash apps.

## Features

- Powered by **Quill 2** (`quill@^2.0.3`) with full format support (`color`, `background`, `align`, `header`, `list`, `code-block`, `link`, `image`, `table`, etc.)
- Compatible with **Dash 3 & 4** and **React 18 & 19** (no deprecated `findDOMNode` or `defaultProps`)
- Real-time content updates (`value` HTML and `charCount`) without cursor jumping
- Customizable toolbar (`modules`) and format whitelist (`formats`)
- Built-in `'snow'`, `'bubble'`, and `'core'` themes
- Dynamic `readOnly`, `placeholder`, and optional `maxLength` enforcement
- Cross-language support (Python, R, Julia)

## Installation

```bash
pip install dash-quill
```

For R:
```R
install.packages("dashQuill")
```

For Julia:
```julia
using Pkg
Pkg.add("DashQuill")
```

## Basic Usage

### Python
```python
from dash import Dash, Input, Output, html
import dash_quill

app = Dash(__name__)

app.layout = html.Div([
    dash_quill.Quill(
        id='editor',
        value='<p>Hello World!</p>',
        placeholder='Start writing...',
        theme='snow',
    ),
    html.Div(id='output'),
])


@app.callback(
    Output('output', 'children'),
    Input('editor', 'value'),
    Input('editor', 'charCount'),
)
def display_output(value, char_count):
    return f'Characters: {char_count} | HTML: {value}'


if __name__ == '__main__':
    app.run(debug=True)
```

### R
```R
library(dash)
library(dashQuill)

app <- Dash$new()

app$layout(
    htmlDiv(list(
        dreQuill(
            id='editor',
            value='Hello World!',
            placeholder='Start writing...'
        )
    ))
)

app$run_server()
```

### Julia
```julia
using Dash
using DashQuill

app = dash()

app.layout = html_div() do
    dre_quill(
        id="editor",
        value="Hello World!",
        placeholder="Start writing..."
    )
end

run_server(app)
```

## Component Properties

| Property | Type | Description | Default |
|----------|------|-------------|---------|
| `id` | `string` | The ID used to identify this component in Dash callbacks | `None` |
| `value` | `string` | The editor content as an HTML string | `""` |
| `charCount` | `number` | Number of characters in the editor (excluding HTML markup) | `None` (auto-updated) |
| `maxLength` | `number` | Maximum character limit (unlimited when `None`) | `None` |
| `placeholder` | `string` | Placeholder text displayed when the editor is empty | `""` |
| `readOnly` | `boolean` | Whether to render the editor in read-only mode | `False` |
| `theme` | `'snow' \| 'bubble' \| 'core'` | Editor theme | `'snow'` |
| `modules` | `dict` | Quill modules configuration (set `{'toolbar': False}` to hide toolbar) | Default toolbar + clipboard |
| `formats` | `list[str]` | Optional whitelist of allowed Quill format names (all Quill 2 formats enabled when omitted) | `None` |
| `bounds` | `string` | Optional CSS selector for the bounding container of Quill tooltips/popups | `None` |
| `className` | `string` | Optional CSS class name for the outer wrapper element | `None` |
| `style` | `dict` | Optional inline CSS styles for the outer wrapper element | `None` |

## Development

### Setting Up Development Environment

1. Clone the repository and install dependencies:
```bash
# Install npm packages (Node 18+)
npm install

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows

# Install Python dependencies
pip install -r requirements.txt

# Install test dependencies (optional)
pip install -r tests/requirements.txt
```

2. Build and run the demo app:
```bash
npm run build
python usage.py
```

Visit http://localhost:8050 in your web browser to see the demo.

### Testing

```bash
# Run browser tests (Dash 4 default React 18)
pytest --headless tests/

# Run browser tests against React 19
REACT_VERSION=19.2.4 pytest --headless tests/
```

### Building & Releasing

```bash
npm run build
python -m build
```

Publishing a GitHub Release automatically builds and publishes the package to PyPI via `.github/workflows/publish.yml` (using PyPI Trusted Publishing).

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md) for guidelines on contributing to this project.

## Community

- Report bugs or request features on [GitHub Issues](https://github.com/pandamodium/dash-quill/issues)
- Get help on the [Dash Community Forum](https://community.plotly.com/c/dash)
- Find more Dash components at [GitHub Topics: plotly-dash](https://github.com/topics/plotly-dash)

## License

This project is licensed under the MIT License - see the [LICENSE](./LICENSE) file for details.
