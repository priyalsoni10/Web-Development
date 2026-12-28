let HistoryData = document.getElementById('HistoryData');
let ResultData = document.getElementById('ResultData');

let Btns = document.getElementsByClassName('btn');
for(let button of Btns){
    button.onclick = ()=>{
        let BtnText = button.innerText;
        if(BtnText == "C"){
            HistoryData.innerText = "";
            ResultData.innerText = "";
        }
        else if(BtnText == "CE")
{
            ResultData.innerText = ResultData.innerText.slice(0,-1);
        
}        else if(BtnText == "X2"){
           ResultData.innerText =ResultData.innerText**2

        }
        else if(BtnText == "="){
            HistoryData.innerText = ResultData.innerText + " = ";
            ResultData.innerText = eval(ResultData.innerText);


        }

        else{
            ResultData.innerText += BtnText;
        }

    }
}