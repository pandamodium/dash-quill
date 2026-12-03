# AUTO GENERATED FILE - DO NOT EDIT

#' @export
dreQuill <- function(id=NULL, bounds=NULL, charCount=NULL, className=NULL, formats=NULL, maxLength=NULL, modules=NULL, placeholder=NULL, readOnly=NULL, style=NULL, theme=NULL, value=NULL) {
    
    props <- list(id=id, bounds=bounds, charCount=charCount, className=className, formats=formats, maxLength=maxLength, modules=modules, placeholder=placeholder, readOnly=readOnly, style=style, theme=theme, value=value)
    if (length(props) > 0) {
        props <- props[!vapply(props, is.null, logical(1))]
    }
    component <- list(
        props = props,
        type = 'Quill',
        namespace = 'dash_quill',
        propNames = c('id', 'bounds', 'charCount', 'className', 'formats', 'maxLength', 'modules', 'placeholder', 'readOnly', 'style', 'theme', 'value'),
        package = 'dashQuill'
        )

    structure(component, class = c('dash_component', 'list'))
}
