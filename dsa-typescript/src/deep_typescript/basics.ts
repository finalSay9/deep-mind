
let numbers: number[] = [1,2,3,5,6,7,8,9];

let missed_trans: number[] = [];

for(let num of numbers){
    if(!numbers.includes(num))
        console.log(num)
}