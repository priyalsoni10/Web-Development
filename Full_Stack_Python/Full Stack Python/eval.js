let q = "5-3+7";
console.log(eval(q));

// Slice Method-> ye method string ke andar se koi bhi part nikalne ke liye use hota h
// Array ka ek part copy karta hai,
// original array change nahi hota.
// array.slice(start, end)
let a = "Hello";
console.log(a.slice(0,-1)); // Hell

// Splice Method-> ye method array ke andar se koi bhi part nikalne ke liye use hota h
// original array change hota hai. 
// (elements delete / add / replace kar sakta hai)
// array.splice(start, deleteCount, item1, item2, ...)

const arr = [1,2,3,4,5];
let deleteElement = arr.splice(3,1); // 4
console.log(arr); // [1,2,3,5]  
console.log(deleteElement); // 4

const arr1 = [1,2,3,4,5];
let addElement1 = arr1.splice(2,0,6,7); // koi element delete nahi hoga but 6,7 add ho jayenge
console.log(arr1); // [1,2,6,7,3,4,5]
// console.log(addElement1); // [] -> kyoki koi element delete nahi hua

const arr2 = [1,2,3,4,5];
let addElement2 = arr2.splice(2,1,8); // 3 delete hoga aur 8 add ho 
console.log(arr2); // [1,2,8,4,5]
console.log(addElement2); // [3] -> kyoki 3 delete hua h