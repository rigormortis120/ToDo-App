
const modal_form=document.getElementsByClassName("modal-form")[0];

const modalLabel=document.getElementById("modal-label");
const submitBtn=document.getElementsByClassName("submit-btn")[0];

const modalText=document.getElementById("modal-text");
const modalAuthor=document.getElementById("modal-author");
const modalId=document.getElementById("modal-id");
const modalDate=document.getElementById("modal-date");
const modalTime=document.getElementById("modal-time");

modalAuthor.readOnly=true;

const modalBtns=document.getElementsByClassName("modal-btns")[0];





function openModal(id,name,author,type,endDate,endTime,priority){
   
   console.log(type);
    if(type=='edit'){
        modal_form.setAttribute("action","/edit");
        
        // button and label
        modalLabel.innerHTML="Edit task";
        submitBtn.innerHTML="Change";
        

        //time inputs
        
        modalDate.value=endDate;
        modalTime.value=endTime[0]+endTime[1]+":"+endTime[2]+endTime[3];
        if (endDate){
            console.log(modalDate)

    
        }

        // inputs
        
        modalText.value=name;
        modalAuthor.value=author;
        document.getElementById("modal-priority").value=priority;
    }
    else{
        console.log("changing name to 0")
        modal_form.setAttribute("action","/add");
        // button and label
        modalLabel.innerHTML="New task";
        submitBtn.innerHTML="Add";

        // inputs
        modalAuthor.value=author;
        document.getElementById("modal-priority").value=3;
    }

    
    modalId.value=id
    modalBtns.style.display="flex";
    modal_form.classList.toggle("showModal");

}





function closeModal(){
    modal_form.classList.toggle("showModal");
    modalBtns.style.display="none";
    modalText.value="";
}






function openOptions(){
    const siblings = Array.from(this.parentNode.children).filter(child => child !== this);
    
    siblings[0].classList.toggle("openOptions");
}


// CLOSE OPTIONS WHEN PRESSED BUTTON
function closeOptions(){
    const btns = document.getElementsByClassName("openOptions");
    
    
    Array.from(btns).forEach(element => {
        element.classList.toggle("openOptions");
    });
}


function taskDone(btn){
    const task=btn.parentNode.parentNode.parentNode.parentNode;

    console.log(btn.innerHTML);
    if (task.classList.contains("done-block")){
        btn.innerHTML=' <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="icon icon-tabler icons-tabler-outline icon-tabler-checks"><path stroke="none" d="M0 0h24v24H0z" fill="none"></path><path d="M7 12l5 5l10 -10"></path><path d="M2 12l5 5m5 -5l5 -5"></path></svg> Mark as done';
    }
    else{
        btn.innerHTML=' <svg  xmlns="http://www.w3.org/2000/svg"  width="24"  height="24"  viewBox="0 0 24 24"  fill="none"  stroke="currentColor"  stroke-width="2"  stroke-linecap="round"  stroke-linejoin="round"  class="icon icon-tabler icons-tabler-outline icon-tabler-x"><path stroke="none" d="M0 0h24v24H0z" fill="none"/><path d="M18 6l-12 12" /><path d="M6 6l12 12" /></svg> Mark as Undone';
    }



    task.classList.toggle("done-block");
}



// SCROLL TO TOP BUTTON
const scrollBtn=document.querySelector("#scrollBtn");
console.log(scrollBtn);





//small test
window.addEventListener('scroll', function() {
    if(window.scrollY > 20){
        scrollBtn.style.display="flex";

        scrollBtn.classList="showScroll";

    }
    else{
        if (scrollBtn.classList.contains("showScroll")){
            scrollBtn.classList.remove("showScroll");
        }
        scrollBtn.style.display="none";
    }
});
    


function scrollTop(){
    window.scrollTo({top: 0, behavior: 'smooth'});
}



document.querySelectorAll('.block').forEach(block => {
  block.addEventListener('click', function (e) {
    // Prevent toggle if clicking inside overlay buttons
    if (e.target.closest('.block-buttons')) return;

    this.classList.toggle('blurred');
  });
});

function closeOverlay(btn) {
  const block = btn.closest('.block');
  block.classList.remove('blurred');
}






function convertDate(date){
    date=date.split("-");
    return (date[2]+"-"+date[1]+"-"+date[0]);
};


function logTime(){
    console.log(modalTime.value)
}

