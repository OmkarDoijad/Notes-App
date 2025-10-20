import { useEffect, useState } from "react";

const API = import.meta.env.VITE_API_URL;

export default function App() {
  const [notes, setNotes] = useState([]);
  const [title, setTitle] = useState("");
  const [content, setContent] = useState("");

  async function loadNotes() {
    const res = await fetch(`${API}/notes`);
    const data = await res.json();
    setNotes(data);
  }

  async function delNote(id) {
  const res = await fetch(`${API}/notes/${id}`, { method: "DELETE" });
  if (res.ok) {
    // optimistic update (faster UI)
    setNotes(curr => curr.filter(n => n.id !== id));
  } else {
    alert("Failed to delete");
  }
}


  async function addNote(e) {
    e.preventDefault();
    if (!title.trim() || !content.trim()) return;
    const res = await fetch(`${API}/notes`, {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify({ title, content })
    });
    if (res.ok) {
      setTitle(""); setContent("");
      loadNotes();
    } else {
      alert("Failed to add note");
    }
  }

  useEffect(() => { loadNotes(); }, []);

  return (
    <div style={{maxWidth: 720, margin:"2rem auto", fontFamily:"system-ui"}}>
      <h1>Notes</h1>
      <form onSubmit={addNote} style={{display:"grid", gap:8, marginBottom:24}}>
        <input placeholder="Title" value={title} onChange={e=>setTitle(e.target.value)} />
        <textarea rows={4} placeholder="Content" value={content} onChange={e=>setContent(e.target.value)} />
        <button type="submit">Add</button>
      </form>

      <ul style={{display:"grid", gap:12, padding:0, listStyle:"none"}}>
        {notes.map(n => (
          <li key={n.id} style={{border:"1px solid #ddd", borderRadius:8, padding:12}}>
  <div style={{display:"flex", justifyContent:"space-between", alignItems:"center"}}>
    <strong>{n.title}</strong>
    <button onClick={() => delNote(n.id)}>Delete</button>
  </div>
  <p style={{marginTop:8}}>{n.content}</p>
</li>

        ))}
      </ul>
    </div>
  );
}
