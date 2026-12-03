import React, {useEffect, useRef} from 'react';
import QuillEditor from 'quill';
import 'quill/dist/quill.snow.css';
import 'quill/dist/quill.bubble.css';
import {propTypes} from '../components/Quill.react';

const normalizeFormats = (formats) => {
    if (!Array.isArray(formats)) {
        return undefined;
    }
    const normalized = [];
    for (const fmt of formats) {
        // Quill 2 merged the legacy 'bullet' format into 'list'
        const mapped = fmt === 'bullet' ? 'list' : fmt;
        if (!normalized.includes(mapped)) {
            normalized.push(mapped);
        }
    }
    return normalized;
};

const getCharCount = (quill) => {
    return Math.max(0, quill.getLength() - 1);
};

const setEditorHtml = (quill, html) => {
    const safeHtml = html || '';
    if (!safeHtml) {
        quill.setText('', 'silent');
        return;
    }
    const delta = quill.clipboard.convert({html: safeHtml});
    quill.setContents(delta, 'silent');
};

const Quill = ({
    id,
    value = '',
    maxLength = null,
    charCount,
    modules,
    formats,
    placeholder = '',
    readOnly = false,
    theme = 'snow',
    bounds,
    className,
    style,
    setProps,
}) => {
    const containerRef = useRef(null);
    const quillRef = useRef(null);
    const lastHtmlRef = useRef(null);

    const setPropsRef = useRef(setProps);
    const maxLengthRef = useRef(maxLength);
    const valueRef = useRef(value);
    const charCountRef = useRef(charCount);
    const placeholderRef = useRef(placeholder);
    const readOnlyRef = useRef(readOnly);

    setPropsRef.current = setProps;
    maxLengthRef.current = maxLength;
    valueRef.current = value;
    charCountRef.current = charCount;
    placeholderRef.current = placeholder;
    readOnlyRef.current = readOnly;

    const serializedModules =
        modules === undefined ? undefined : JSON.stringify(modules);
    const serializedFormats =
        formats === undefined ? undefined : JSON.stringify(formats);

    // Initialize and clean up the Quill 2 instance when structural options change
    useEffect(() => {
        const container = containerRef.current;
        if (!container) {
            return undefined;
        }

        const editorEl = document.createElement('div');
        container.innerHTML = '';
        container.appendChild(editorEl);

        const options = {
            theme: theme === 'core' ? null : theme || 'snow',
            placeholder: placeholderRef.current || '',
            readOnly: Boolean(readOnlyRef.current),
        };

        if (serializedModules !== undefined) {
            // Deep-clone so Quill does not mutate caller-owned props
            options.modules = JSON.parse(serializedModules);
        }

        if (serializedFormats !== undefined) {
            const parsedFormats = normalizeFormats(
                JSON.parse(serializedFormats)
            );
            if (parsedFormats !== undefined) {
                options.formats = parsedFormats;
            }
        }

        if (bounds) {
            options.bounds = bounds;
        }

        const quill = new QuillEditor(editorEl, options);
        quillRef.current = quill;

        const initialValue = valueRef.current || '';
        setEditorHtml(quill, initialValue);
        lastHtmlRef.current = initialValue;

        const initialLen = getCharCount(quill);
        if (
            setPropsRef.current &&
            charCountRef.current !== initialLen
        ) {
            setPropsRef.current({charCount: initialLen});
        }

        const handleTextChange = (_delta, _oldDelta, source) => {
            if (source !== 'user') {
                return;
            }

            const limit = maxLengthRef.current;
            const currentLen = getCharCount(quill);
            if (
                typeof limit === 'number' &&
                limit >= 0 &&
                currentLen > limit
            ) {
                quill.deleteText(limit, currentLen - limit, 'silent');
            }

            const finalLen = getCharCount(quill);
            const html =
                finalLen === 0
                    ? ''
                    : quill.getSemanticHTML().replace(/&nbsp;/g, ' ');
            lastHtmlRef.current = html;

            if (setPropsRef.current) {
                setPropsRef.current({
                    value: html,
                    charCount: finalLen,
                });
            }
        };

        quill.on('text-change', handleTextChange);

        return () => {
            quill.off('text-change', handleTextChange);
            quillRef.current = null;
            container.innerHTML = '';
        };
    }, [theme, serializedModules, serializedFormats, bounds]);

    // Sync external value updates from Dash callbacks without disturbing user cursor
    useEffect(() => {
        const quill = quillRef.current;
        if (!quill) {
            return;
        }
        const incoming = value || '';
        if (incoming === lastHtmlRef.current) {
            return;
        }
        setEditorHtml(quill, incoming);
        lastHtmlRef.current = incoming;

        const newLen = getCharCount(quill);
        if (setPropsRef.current && charCountRef.current !== newLen) {
            setPropsRef.current({charCount: newLen});
        }
    }, [value]);

    // Sync readOnly prop dynamically without recreating the editor
    useEffect(() => {
        if (quillRef.current) {
            quillRef.current.enable(!readOnly);
        }
    }, [readOnly]);

    // Sync placeholder prop dynamically without recreating the editor
    useEffect(() => {
        if (quillRef.current) {
            quillRef.current.root.dataset.placeholder = placeholder || '';
        }
    }, [placeholder]);

    return (
        <div id={id} className={className} style={style}>
            <div ref={containerRef} />
        </div>
    );
};

Quill.propTypes = propTypes;

export default Quill;