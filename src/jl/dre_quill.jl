# AUTO GENERATED FILE - DO NOT EDIT

export dre_quill

"""
    dre_quill(;kwargs...)

A Quill component.
Quill is a rich text editor component for Dash, powered by Quill 2.
It renders a WYSIWYG editor whose HTML content is controlled via the
`value` property and reports edits and character count back to Dash
callbacks.
Keyword arguments:
- `id` (String; optional): The ID used to identify this component in Dash callbacks.
- `bounds` (String; optional): Optional CSS selector for the bounding container of Quill tooltips and
popups.
- `charCount` (Real; optional): The number of characters in the editor (excluding HTML markup).
- `className` (String; optional): Optional CSS class name for the outer wrapper element.
- `formats` (Array of Strings; optional): Optional list of Quill format names allowed in the editor.
When omitted, all Quill 2 formats are enabled.
- `maxLength` (Real; optional): Maximum number of characters allowed in the editor (excluding HTML).
When omitted or null, no character limit is enforced.
- `modules` (Dict; optional): Quill modules configuration object, such as `toolbar`, `clipboard`,
`history`, `keyboard`, or `table`.
Set `{'toolbar': False}` to hide the toolbar.
- `placeholder` (String; optional): Placeholder text displayed when the editor is empty.
- `readOnly` (Bool; optional): Whether to render the editor in read-only mode.
- `style` (Dict; optional): Optional inline styles for the outer wrapper element.
- `theme` (a value equal to: 'snow', 'bubble', 'core'; optional): Editor theme: `'snow'` (default toolbar), `'bubble'` (floating tooltip),
or `'core'` (minimal unstyled editor).
- `value` (String; optional): The HTML content displayed in the editor.
"""
function dre_quill(; kwargs...)
        available_props = Symbol[:id, :bounds, :charCount, :className, :formats, :maxLength, :modules, :placeholder, :readOnly, :style, :theme, :value]
        wild_props = Symbol[]
        return Component("dre_quill", "Quill", "dash_quill", available_props, wild_props; kwargs...)
end

