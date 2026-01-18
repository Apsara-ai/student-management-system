function addStudent() {
    let name = document.getElementById("name").value;
    let roll = document.getElementById("roll").value;
    let dept = document.getElementById("dept").value;
    let email = document.getElementById("email").value;

    if (name === "" || roll === "" || dept === "" || email === "") {
        alert("Please fill all fields");
        return;
    }

    let table = document.getElementById("studentTable");

    let row = table.insertRow();
    row.insertCell(0).innerText = name;
    row.insertCell(1).innerText = roll;
    row.insertCell(2).innerText = dept;
    row.insertCell(3).innerText = email;

    let deleteCell = row.insertCell(4);
    let deleteBtn = document.createElement("button");
    deleteBtn.innerText = "Delete";
    deleteBtn.onclick = function () {
        table.deleteRow(row.rowIndex - 1);
    };
    deleteCell.appendChild(deleteBtn);

    document.getElementById("name").value = "";
    document.getElementById("roll").value = "";
    document.getElementById("dept").value = "";
    document.getElementById("email").value = "";
}
