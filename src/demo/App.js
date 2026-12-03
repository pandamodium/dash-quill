import React, {useState} from 'react';
import {Quill} from '../lib';

const App = () => {
    const [state, setState] = useState({
        value: '<p>Hello <strong>Quill 2</strong>!</p>',
        charCount: 14,
    });

    const setProps = (newProps) => {
        setState((prev) => ({...prev, ...newProps}));
    };

    return (
        <div>
            <Quill
                id="demo-quill"
                placeholder="Start writing..."
                setProps={setProps}
                {...state}
            />
        </div>
    );
};

export default App;
