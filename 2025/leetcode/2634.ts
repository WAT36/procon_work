type Fn = (n: number, i: number) => any

function filter(arr: number[], fn: Fn): number[] {
    let ansarr=[]
    for(let i=0;i<arr.length;i++){
        if(fn(arr[i],i)){
            ansarr.push(arr[i])
        }
    }
    return ansarr
};