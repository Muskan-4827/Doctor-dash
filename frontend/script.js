const API = "http://localhost:8001";
let token = "";

// TAB SWITCH
function openTab(tabName) {
    document.querySelectorAll(".tab").forEach(t => t.style.display = "none");
    document.getElementById(tabName).style.display = "block";
}

// DEFAULT TAB
openTab("patients");

// LOGIN
async function login() {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    const res = await fetch(`${API}/login`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username, password })
    });

    const data = await res.json();
    token = data.token;
    alert("Logged in!");
}

// ADD PATIENT
async function addPatient() {
    const name = document.getElementById("name").value;
    const disease = document.getElementById("disease").value;

    await fetch(`${API}/patients/?name=${name}&disease=${disease}`, {
        method: "POST"
    });

    alert("Patient Added!");
}

// SEARCH
async function search() {
    const q = document.getElementById("searchInput").value;

    const res = await fetch(`${API}/patients/search?name=${q}`);
    const data = await res.json();

    const list = document.getElementById("list");
    list.innerHTML = "";

    data.forEach(p => {
        const li = document.createElement("li");
        li.innerText = `${p.name} - ${p.disease}`;
        list.appendChild(li);
    });
}

// UPLOAD
async function upload() {
    const file = document.getElementById("file").files[0];

    const form = new FormData();
    form.append("file", file);

    await fetch(`${API}/media/upload`, {
        method: "POST",
        body: form
    });

    alert("Uploaded!");
}

// MEDIA STATUS
async function loadMedia() {
    const res = await fetch(`${API}/media`);
    const data = await res.json();

    const list = document.getElementById("mediaList");
    list.innerHTML = "";

    data.forEach(m => {
        const li = document.createElement("li");
        li.innerText = `${m.file_path} - ${m.status}`;
        list.appendChild(li);
    });
}