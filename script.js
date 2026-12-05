const tabella = document.getElementById('tabella')
const order = document.getElementById('order')
const order_label = document.getElementById('order-label')
order_label.textContent=order.value

function crea_linea(lista){
    const tr = document.createElement('tr')
    tr.removeAttribute('id')
    for (let i=0; i<lista.length; i++){
        const td = document.createElement('td')
        td.textContent=lista[i]
        tr.appendChild(td)
    }
    tabella.appendChild(tr)
}

order.addEventListener('change', async()=>{
    order_label.textContent=order.value
    let url = order.value.trim().toLowerCase()
    dati = await from_python(`http://127.0.0.1:5000/api/${url}`)
    console.log(dati)
    for (let i=0; i<dati.length; i++){
        let current = dati[i]
        crea_linea([
            current['nome'],
            current['popolazione'],
            current['sigla'],
            current['densità']+' ab/km²',
            current['superficie']+' km²',
        ])
    }
})

async function from_python(url) {
    const risposta = await fetch(url)
    return risposta.json()
}
