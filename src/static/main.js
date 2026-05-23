// @ts-check
const HTTP_STATUS_OK = 200;

/**
  * @param {HTMLFormElement} form 
  * @returns {Promise<FormData>}
  */
async function collect_formdata(form) {
  const formdata = new FormData();
  const today = new Date();
  const creation_date = today.getFullYear().toString() + "-" + today.getMonth().toString().padStart(2, "0") + "-" + today.getDate().toString().padStart(2, "0");
  formdata.set("creation_date", creation_date);
  for (const child of form.children) {
    for (const inner_child of child.children) {
      if (!(inner_child instanceof HTMLInputElement)) {
        console.log("inner_child: ", inner_child);
        continue;
      }

      if (inner_child.type == "checkbox") {
        formdata.set(inner_child.name, inner_child.checked.toString())
        continue;
      }

      formdata.set(inner_child.name, inner_child.value);
    }
  }
  return formdata;
}

async function parkings_create() {
  const dialog = document.getElementById("parking-dialog");
  if (dialog === null || dialog === undefined || !(dialog instanceof HTMLDialogElement)) {
    console.log("dialog: ", dialog);
    alert("HTML malformed. Please reload the page");
    return;
  }

  const form = document.getElementById("parking-create-form");
  if (form === null || form === undefined || !(form instanceof HTMLFormElement)) {
    console.log("form: ", form);
    alert("HTML malformed. Please reload the page");
    return;
  }

  const url = form.getAttribute("action");
  if (url === null || url === undefined) {
    console.log("url: ", url);
    alert("HTML malformed. Please reload the page");
    return;
  }

  const table = document.getElementById("parkings-table");
  if (table === null || table === undefined || !(table instanceof HTMLTableElement)) {
    console.log("table: ", table);
    alert("HTML malformed. Please reload the page");
    return;
  }

  const tbody = table.tBodies[0];
  if (tbody === null || tbody === undefined || !(tbody instanceof HTMLTableSectionElement)) {
    console.log("tbody: ", tbody);
    alert("HTML malformed. Please reload the page");
    return;
  }

  const fetch_result = await fetch(url, {
    method: "GET",
  });

  dialog.showModal();
  dialog.innerHTML = await fetch_result.text();
  const dform = dialog.children[0].children[0];
  if (dform === null || dform === undefined || !(dform instanceof HTMLFormElement)) {
    console.log("dform: ", dform);
    alert("Dialog is malformed");
    return;
  }
  dform.onsubmit = async (ev) => {
    ev.preventDefault();
    const formdata = await collect_formdata(dform)

    const row_fetch_result = await fetch(url, {
      "method": "POST",
      "body": formdata,
    });

    if (row_fetch_result.status !== HTTP_STATUS_OK) {
      alert("Couldn't update value");
      return;
    }

    const row = document.createElement("tr");
    tbody.append(row);
    row.outerHTML = await row_fetch_result.text();
    dialog.close();
  }
}

/**
 * @param {number} id 
 */
async function parkings_edit(id) {
  const dialog = document.getElementById("parking-dialog");
  if (dialog === null || dialog === undefined || !(dialog instanceof HTMLDialogElement)) {
    console.log("dialog: ", dialog);
    alert("HTML malformed. Please reload the page");
    return;
  }

  dialog.showModal();

  const table = document.getElementById("parkings-table");
  if (table === null || table === undefined || !(table instanceof HTMLTableElement)) {
    console.log("table: ", table);
    alert("HTML malformed. Please reload the page");
    return;
  }

  const tbody = table.tBodies[0];
  if (tbody === null || tbody === undefined || !(tbody instanceof HTMLTableSectionElement)) {
    console.log("tbody: ", tbody);
    alert("HTML malformed. Please reload the page");
    return;
  }

  const row = document.getElementById("parkings-row:" + id.toString());
  if (row === null || row === undefined || !(row instanceof HTMLTableRowElement)) {
    console.log("row: ", row);
    alert("HTML malformed. Please reload the page");
    return;
  }

  const form = document.getElementById("parkings-edit:" + id.toString());
  if (form === null || form === undefined || !(form instanceof HTMLFormElement)) {
    console.log("form: ", form);
    alert("HTML malformed. Please reload the page");
    return;
  }

  const url = form.getAttribute("action");
  if (url === null || url === undefined) {
    console.log("url: ", url);
    alert("HTML malformed. Please reload the page");
    return;
  }

  const fetch_result = await fetch(url, {
    method: "GET",
  });
  console.log("fetch_result: ", fetch_result);
  if (fetch_result.status !== HTTP_STATUS_OK) {
    alert("Couldn't start editing: network issues (probably)");
    return;
  }
  const body = await fetch_result.text();
  console.log("body: ", body);
  dialog.innerHTML = body;
  await new Promise((resolve, reject) => setTimeout(() => resolve(null), 100));
  const dform = dialog.children[0].children[0];
  if (dform === null || dform === undefined || !(dform instanceof HTMLFormElement)) {
    console.log("dform: ", dform);
    alert("Dialog is malformed");
    return;
  }
  dform.onsubmit = async (ev) => {
    ev.preventDefault();
    const formdata = await collect_formdata(dform)

    const row_fetch_result = await fetch(url, {
      "method": "POST",
      "body": formdata,
    });

    if (row_fetch_result.status !== HTTP_STATUS_OK) {
      alert("Couldn't update value");
      return;
    }

    row.outerHTML = await row_fetch_result.text();
    dialog.close();
  }
}

/**
  * @param {number} id
  */
async function parkings_delete(id) {
  const row = document.getElementById("parkings-row:" + id.toString());
  if (row === null || row === undefined || !(row instanceof HTMLTableRowElement)) {
    console.log("row: ", row);
    alert("HTML malformed. Please reload the page");
    return;
  }

  row.remove()
}
