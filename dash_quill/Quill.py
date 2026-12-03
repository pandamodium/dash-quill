# AUTO GENERATED FILE - DO NOT EDIT

import typing  # noqa: F401
from typing_extensions import TypedDict, NotRequired, Literal # noqa: F401
from dash.development.base_component import Component, _explicitize_args
try:
    from dash.types import NumberType  # noqa: F401
except ImportError:
    # Backwards compatibility for dash<=4.1.0
    if typing.TYPE_CHECKING:
        raise
    NumberType = typing.Union[  # noqa: F401
        typing.SupportsFloat, typing.SupportsInt, typing.SupportsComplex
    ]

ComponentSingleType = typing.Union[str, int, float, Component, None]
ComponentType = typing.Union[
    ComponentSingleType,
    typing.Sequence[ComponentSingleType],
]


class Quill(Component):
    """A Quill component.
Quill is a rich text editor component for Dash, powered by Quill 2.
It renders a WYSIWYG editor whose HTML content is controlled via the
`value` property and reports edits and character count back to Dash
callbacks.

Keyword arguments:

- id (string; optional):
    The ID used to identify this component in Dash callbacks.

- bounds (string; optional):
    Optional CSS selector for the bounding container of Quill tooltips
    and popups.

- charCount (number; optional):
    The number of characters in the editor (excluding HTML markup).

- className (string; optional):
    Optional CSS class name for the outer wrapper element.

- formats (list of strings; optional):
    Optional list of Quill format names allowed in the editor. When
    omitted, all Quill 2 formats are enabled.

- maxLength (number; optional):
    Maximum number of characters allowed in the editor (excluding
    HTML). When omitted or None, no character limit is enforced.

- modules (dict; default {    toolbar: [        [{font: []}],        [{size: []}],        ['bold', 'italic', 'underline'],        [{list: 'ordered'}, {list: 'bullet'}],    ],    clipboard: {        matchVisual: False,    },}):
    Quill modules configuration object, such as `toolbar`,
    `clipboard`, `history`, `keyboard`, or `table`. Set `{'toolbar':
    False}` to hide the toolbar.

- placeholder (string; default ''):
    Placeholder text displayed when the editor is empty.

- readOnly (boolean; default False):
    Whether to render the editor in read-only mode.

- theme (a value equal to: 'snow', 'bubble', 'core'; default 'snow'):
    Editor theme: `'snow'` (default toolbar), `'bubble'` (floating
    tooltip), or `'core'` (minimal unstyled editor).

- value (string; default ''):
    The HTML content displayed in the editor."""
    _children_props: typing.List[str] = []
    _base_nodes = ['children']
    _namespace = 'dash_quill'
    _type = 'Quill'


    def __init__(
        self,
        id: typing.Optional[typing.Union[str, dict]] = None,
        value: typing.Optional[str] = None,
        maxLength: typing.Optional[NumberType] = None,
        charCount: typing.Optional[NumberType] = None,
        modules: typing.Optional[dict] = None,
        formats: typing.Optional[typing.Sequence[str]] = None,
        placeholder: typing.Optional[str] = None,
        readOnly: typing.Optional[bool] = None,
        theme: typing.Optional[Literal["snow", "bubble", "core"]] = None,
        bounds: typing.Optional[str] = None,
        className: typing.Optional[str] = None,
        style: typing.Optional[typing.Any] = None,
        **kwargs
    ):
        self._prop_names = ['id', 'bounds', 'charCount', 'className', 'formats', 'maxLength', 'modules', 'placeholder', 'readOnly', 'style', 'theme', 'value']
        self._valid_wildcard_attributes =            []
        self.available_properties = ['id', 'bounds', 'charCount', 'className', 'formats', 'maxLength', 'modules', 'placeholder', 'readOnly', 'style', 'theme', 'value']
        self.available_wildcard_properties =            []
        _explicit_args = kwargs.pop('_explicit_args')
        _locals = locals()
        _locals.update(kwargs)  # For wildcard attrs and excess named props
        args = {k: _locals[k] for k in _explicit_args}

        super(Quill, self).__init__(**args)

setattr(Quill, "__init__", _explicitize_args(Quill.__init__))
