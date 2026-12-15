const square = x => x ** 2;
console.log(square(5));

const cube = function(x) {
    return x ** 3;
}
console.log(cube(5));

const roundTo = (n, step) => {
    const remainder = n % step;
    // return n - remainder + (remainder > step / 2 ? step : 0)
    if (remainder > step / 2) {
        return n - remainder + step;
    }
    else return n - remainder
}
console.log(roundTo(23, 10));
console.log(roundTo(27, 10));

function roundToWithDefault(n, step=1) {
    const remainder = n % step;
    return n - remainder + (remainder > step / 2 ? step : 0);
}
console.log(roundToWithDefault(4.6));
console.log(roundToWithDefault(4.6, 10));


const hummus = function(factor) {
    const ingredient = function(amount, unit, name) {
        const ingredientAmount = factor * amount;
        if (ingredientAmount > 1) {
            unit += "s";
        }
        const printIngredient = `${ingredientAmount} ${unit} ${name}`;
        console.log(printIngredient);
    }
    ingredient(1, "can", "chickpeas");
    ingredient(0.25, "cup", "tahini");
    ingredient(0.25, "cup", "lemon juice");
    ingredient(1, "clove", "garlic");
    ingredient(2, "tablespoon", "olive oil");
    ingredient(0.5, "teaspoon", "cumin");
}
console.log(hummus(2));

function chicken() {
    return egg()
}

function egg() {
    return chicken()
}

// console.log("Which came first?", chicken());

function minus(a, b) {
    if (b === undefined) return -a;
    return a - b;
}
console.log(minus(4, 2));
console.log(minus(3));

// Closure
function wrapValue(n) {
    let local = n;
    return () => local; 
}
let wrap1 = wrapValue(10);
let wrap2 = wrapValue(2)
console.log(wrap1());
console.log(wrap2());


function multiplier(factor) {
    return number => number * factor;
}
multiplyBy7 = multiplier(7)
console.log(multiplyBy7(4));

// Recursion
function power(base, exponent) {
    if (exponent === 0) return 1;
    return base * power(base,  exponent - 1);
}
console.log(power(2, 3));
console.log(power(5, 3));

function zeroPad(number, width) {
    let string = String(number);
    while(string.length < width) {
        string = "0" + string;
    }
    return string;
}

function printFarmInventory(name, count) {
    console.log(`${zeroPad(count, 3)} ${name}`)
}
printFarmInventory("Cows", 3);
printFarmInventory("Chickens", 16);
printFarmInventory("Pigs", 5)


