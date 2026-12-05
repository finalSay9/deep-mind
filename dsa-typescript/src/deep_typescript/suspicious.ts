
function find_target(numbers: number[], target: number){

    for(let i=0; i < numbers.length; i++) {
        
        for(let j = i+1; j < numbers.length; j++) {
            if(numbers[i] + numbers[j] == target) {
                console.log(`here are our numbers ${numbers[i]}, ${numbers[j]}`)
            }
        }
    }
}

let numbers: number[] = [2, 7, 11, 15, 3, 6];
find_target(numbers,9);