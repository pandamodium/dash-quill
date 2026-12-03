import React from 'react';

export const Quill = React.lazy(() =>
    import(/* webpackChunkName: "Quill" */ './fragments/Quill.react')
);