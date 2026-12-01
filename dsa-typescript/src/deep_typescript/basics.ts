
let numbers: number[] = [1,2,3,5,6,7,9,10,12,15];

let min = Math.min(...numbers);
let max = Math.max(...numbers);
let missed_trans: number[] = [];

for(let i = min; i <= max; i++) {
    if(!numbers.includes(i)){
    missed_trans.push(i)
    }
}

console.log(missed_trans)