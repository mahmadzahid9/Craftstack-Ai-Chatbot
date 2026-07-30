const chatBox = document.getElementById("chat-box");
const messageInput = document.getElementById("message");

messageInput.addEventListener("keydown", function(e){

    if(e.key==="Enter" && !e.shiftKey){

        e.preventDefault();
        sendMessage();

    }

});

messageInput.addEventListener("input",()=>{

    messageInput.style.height="40px";
    messageInput.style.height=messageInput.scrollHeight+"px";

});

function addUserMessage(text){

    const div=document.createElement("div");

    div.className="flex justify-end message";

    div.innerHTML=`
    
    <div class="max-w-[70%] bg-blue-600 text-white px-6 py-4 rounded-3xl rounded-br-md shadow-xl">

        ${text}

    </div>

    `;

    chatBox.appendChild(div);

    chatBox.scrollTop=chatBox.scrollHeight;

}

function addBotMessage(text){

    const div=document.createElement("div");

    div.className="flex justify-start message";

    div.innerHTML=`

    <div class="glass max-w-[75%] text-white px-6 py-5 rounded-3xl rounded-bl-md">

        ${text}

    </div>

    `;

    chatBox.appendChild(div);

    chatBox.scrollTop=chatBox.scrollHeight;

}

function typingIndicator(){

    const div=document.createElement("div");

    div.id="typing";

    div.className="flex justify-start message";

    div.innerHTML=`

    <div class="glass px-6 py-5 rounded-3xl text-white">

        <span class="animate-pulse">●</span>

        <span class="animate-pulse delay-100">●</span>

        <span class="animate-pulse delay-200">●</span>

    </div>

    `;

    chatBox.appendChild(div);

    chatBox.scrollTop=chatBox.scrollHeight;

}

async function sendMessage(){

    const text=messageInput.value.trim();

    if(text==="") return;

    if(chatBox.innerHTML.includes("Welcome back")){

        chatBox.innerHTML="";

    }

    addUserMessage(text);

    messageInput.value="";
    messageInput.style.height="40px";

    typingIndicator();

    const response=await fetch("/chat",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            message:text
        })

    });

    const data=await response.json();

    document.getElementById("typing").remove();

    addBotMessage(data.response);

}