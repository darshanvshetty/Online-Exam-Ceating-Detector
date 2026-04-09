let warnings = 0;

function updateWarning(){
document.getElementById("warningCount").innerText = warnings;
}

// Detect tab switching
document.addEventListener("visibilitychange", function(){

if(document.hidden){

warnings++;
updateWarning();

alert("Warning: Tab switching detected!");

fetch("/report",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
activity:"Tab Switch",
warnings:warnings
})
});

}

});

// Window focus loss
window.onblur = function(){

warnings++;
updateWarning();

alert("Warning: Window focus lost!");

};

// Block copy
document.addEventListener("copy", function(e){

e.preventDefault();

alert("Copying is not allowed!");

});

// Disable right click
document.addEventListener("contextmenu", function(e){

e.preventDefault();

});

// Simple timer
let time = 600;

setInterval(function(){

let minutes = Math.floor(time/60);
let seconds = time%60;

document.getElementById("time").innerText =
minutes + ":" + (seconds<10?"0":"") + seconds;

time--;

},1000);