import { useEffect, useState } from "react";

function App() {
  const [questions, setQuestions] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/questions")
      .then(res => res.json())
      .then(data => setQuestions(data));
  }, []);

  return (
    <div style={{ padding: "20px" }}>
      <h1>QueryNest</h1>
      {questions.map(q => (
        <p key={q.id}>{q.title}</p>
      ))}
    </div>
  );
}

export default App;
