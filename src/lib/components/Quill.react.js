import React from 'react';
import PropTypes from 'prop-types';
import {Quill as RealComponent} from '../LazyLoader';

/**
 * Quill is a rich text editor component for Dash, powered by Quill 2.
 * It renders a WYSIWYG editor whose HTML content is controlled via the
 * `value` property and reports edits and character count back to Dash
 * callbacks.
 */
const Quill = ({
    id,
    value = '',
    maxLength = null,
    charCount,
    modules = {
        toolbar: [
            [{font: []}],
            [{size: []}],
            ['bold', 'italic', 'underline'],
            [{list: 'ordered'}, {list: 'bullet'}],
        ],
        clipboard: {
            matchVisual: false,
        },
    },
    formats,
    placeholder = '',
    readOnly = false,
    theme = 'snow',
    bounds,
    className,
    style,
    setProps,
}) => {
    return (
        <React.Suspense fallback={null}>
            <RealComponent
                id={id}
                value={value}
                maxLength={maxLength}
                charCount={charCount}
                modules={modules}
                formats={formats}
                placeholder={placeholder}
                readOnly={readOnly}
                theme={theme}
                bounds={bounds}
                className={className}
                style={style}
                setProps={setProps}
            />
        </React.Suspense>
    );
};

Quill.propTypes = {
    /**
     * The ID used to identify this component in Dash callbacks.
     */
    id: PropTypes.string,

    /**
     * The HTML content displayed in the editor.
     */
    value: PropTypes.string,

    /**
     * Maximum number of characters allowed in the editor (excluding HTML).
     * When omitted or null, no character limit is enforced.
     */
    maxLength: PropTypes.number,

    /**
     * The number of characters in the editor (excluding HTML markup).
     */
    charCount: PropTypes.number,

    /**
     * Quill modules configuration object, such as `toolbar`, `clipboard`,
     * `history`, `keyboard`, or `table`.
     * Set `{'toolbar': False}` to hide the toolbar.
     */
    modules: PropTypes.object,

    /**
     * Optional list of Quill format names allowed in the editor.
     * When omitted, all Quill 2 formats are enabled.
     */
    formats: PropTypes.arrayOf(PropTypes.string),

    /**
     * Placeholder text displayed when the editor is empty.
     */
    placeholder: PropTypes.string,

    /**
     * Whether to render the editor in read-only mode.
     */
    readOnly: PropTypes.bool,

    /**
     * Editor theme: `'snow'` (default toolbar), `'bubble'` (floating tooltip),
     * or `'core'` (minimal unstyled editor).
     */
    theme: PropTypes.oneOf(['snow', 'bubble', 'core']),

    /**
     * Optional CSS selector for the bounding container of Quill tooltips and
     * popups.
     */
    bounds: PropTypes.string,

    /**
     * Optional CSS class name for the outer wrapper element.
     */
    className: PropTypes.string,

    /**
     * Optional inline styles for the outer wrapper element.
     */
    style: PropTypes.object,

    /**
     * Dash-assigned callback that should be called to report property changes
     * to Dash, to make them available for callbacks.
     */
    setProps: PropTypes.func,
};

export const propTypes = Quill.propTypes;
export default Quill;