% Auto-generated: do not edit by hand
\name{dreQuill}

\alias{dreQuill}

\title{Quill component}

\description{
Quill is a rich text editor component for Dash, powered by Quill 2. It renders a WYSIWYG editor whose HTML content is controlled via the `value` property and reports edits and character count back to Dash callbacks.
}

\usage{
dreQuill(id=NULL, bounds=NULL, charCount=NULL, className=NULL,
formats=NULL, maxLength=NULL, modules=NULL,
placeholder=NULL, readOnly=NULL, style=NULL, theme=NULL,
value=NULL)
}

\arguments{
\item{id}{Character. The ID used to identify this component in Dash callbacks.}

\item{bounds}{Character. Optional CSS selector for the bounding container of Quill tooltips and
popups.}

\item{charCount}{Numeric. The number of characters in the editor (excluding HTML markup).}

\item{className}{Character. Optional CSS class name for the outer wrapper element.}

\item{formats}{List of characters. Optional list of Quill format names allowed in the editor.
When omitted, all Quill 2 formats are enabled.}

\item{maxLength}{Numeric. Maximum number of characters allowed in the editor (excluding HTML).
When omitted or null, no character limit is enforced.}

\item{modules}{Named list. Quill modules configuration object, such as `toolbar`, `clipboard`,
`history`, `keyboard`, or `table`.
Set `{'toolbar': False}` to hide the toolbar.}

\item{placeholder}{Character. Placeholder text displayed when the editor is empty.}

\item{readOnly}{Logical. Whether to render the editor in read-only mode.}

\item{style}{Named list. Optional inline styles for the outer wrapper element.}

\item{theme}{A value equal to: 'snow', 'bubble', 'core'. Editor theme: `'snow'` (default toolbar), `'bubble'` (floating tooltip),
or `'core'` (minimal unstyled editor).}

\item{value}{Character. The HTML content displayed in the editor.}
}

\value{named list of JSON elements corresponding to React.js properties and their values}

