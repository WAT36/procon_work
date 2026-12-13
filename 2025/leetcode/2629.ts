type F = (x: number) => number;

function compose(functions: F[]): F {
    
    return function(x) {
        if(functions.length===0){
            return x
        }

        let ansi=x
        for(let i=functions.length-1;i>=0;i--){
            ansi=functions[i](ansi)
        }
        return ansi
    }
};

/**
 * const fn = compose([x => x + 1, x => 2 * x])
 * fn(4) // 9
 */