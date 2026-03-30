const chat = document.getElementById('chat')
const input = document.getElementById('input')

function addMessage(text,isUser){
    const div =document.createElement('div')
    div.className=`message ${isUser ? 'user' :'agent'}`
    div.textContent=text
    chat.appendChild(div)
    chat.scrollTop = chat.scrollHeight;
}

async function sendMessage(){
    const msg =input.ariaValueMax.trim()
    if(!msg) return;
    addMessage(msg,true)
    input.value=''

    const res= await fetch('/api/chat',{
        method:'POST',
        headers:{'Content-Type':'application/json'},
        body:JSON.stringify({message:msg})
    })

    const reader = res.body.getReader()
    const decoder = new TextDecoder()
    let buffer=''
    while(true){
        const {done,value} = await reader.read()
        if(done) break;
        buffer += decoder.decode(value)
        const lines = buffer.split('\n\n');
        buffer = lines.pop() || '';
        for (const line of lines){
            if(line.startsWith('data:')){
                const data = JSON.parse(line.slice(6))
                addMessage(data.message,false)
            }
        }
    }
}

input.addEventListener('keypress',e=> { if (e.key =="Enter") sendMessage();});