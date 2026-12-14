import {useState} from 'react';

export default function Chat() {
    const [userInput, setUserInput] = useState("");
    

    async function submitHandler(e) {
        e.preventDefault();
        
        const res = await fetch("http://127.0.0.1:8000/api/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: userInput }),
        });
    }

    return (
        <div>
            <form className="userInputForm" onSubmit={submitHandler}>
                <input 
                    id = "user-prompt"
                    name = "user-prompt"
                    type = "text"
                    value = {userInput}
                    onChange={(e) => setUserInput(e.target.value)}
                />
                <button className="submitButton" type="submit">submit</button>
            </form>
        </div>
    );
};