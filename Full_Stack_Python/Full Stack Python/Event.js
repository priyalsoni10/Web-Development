// function Fun(){ -> 1st case->  ye jb use hota h jb ek button pr kaam hoo rha h
//     console.log('Hi');
// }
let Btn = document.getElementById('Btn')
// Btn.onclick = ()=>{
//     // if(confirm("Are you sure?")){
//     //    alert(" Done! "); -> 2nd Case -> ye jb use hota h jb jyada button pr ek hi event perform krna ho(group me event lgane ke leye)
//     // }

// //     let a=prompt("Hello");
// //     alert(a);   ->  3rd Case

//  }

// function fun(){
//     console.log("Button Clicked");
// }
// Btn.onclick = fun;   -> 4th case -> ye tb use hota h jb jis chiz pr event hua ho uske bare me bhi koe details chahea tb

function fun(a){
    console.log("Hii",a);
} // a ke under data event listner bhejega kyonki humne koe argument accept  keeya h uske under data event Listner bhejega click hote samay jitne bhi jankari click hone ki or button ki ya dono(event ki sari information or event kisprhua uski sari information) bhejega

Btn.addEventListener("click" , "fun");