
function find_target(numbers: number[], target: number){

    for(let i=0; i < numbers.length; i++) {
        
        for(let j = i+1; j < numbers.length; j++) {
            if(numbers[i] + numbers[j] == target) {
                console.log(`here are our numbers ${numbers[i]}, ${numbers[j]}`)
            }
        }
    }
}

let numbers: number[] = [1,2,3,4,5,6,7,8,9];
find_target(numbers,17);