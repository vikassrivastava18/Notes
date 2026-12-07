// Creating a Regular Expression pattern

let re1 = new RegExp("abc");
let re2 = /abc/;

// console.log(re1.test("abcderf"));
// console.log(re1.test("abxderf"));

let aPlus = /A\+/;

// console.log(aPlus.test("Vikas B-"));
// console.log(aPlus.test("Akash A+"));
// console.log(/[0-5]/.test("in 1992"));


let dateTime = /\d{1, 2}-\d{1, 2}-\d{4} \d{2}:\d{2}/;
// console.log(dateTime.test("06-12-2026 13:47"));


function isValidDateTimeFormat(dateTimeString) {
    // Regex pattern for MM-DD-YYYY HH:MM
    // [01]\d|2[0-3] ensures the hour is between 00 and 23
    const regex = /^([01]\d|2[0-3])-\d{2}-\d{4} \d{2}:\d{2}$/;

    // The .test() method returns true if the string matches the pattern
    return regex.test(dateTimeString);
}

// --- Examples ---

const date1 = "06-12-2026 13:47"; // Valid format
const date2 = "11-31-2026 25:00"; // Invalid hour (25)
const date3 = "06/12/2026 13:47"; // Wrong delimiter (/)

// console.log(`'${date1}' is valid: ${isValidDateTimeFormat(date1)}`); // Output: true
// console.log(`'${date2}' is valid: ${isValidDateTimeFormat(date2)}`); // Output: false
// console.log(`'${date3}' is valid: ${isValidDateTimeFormat(date3)}`); // Output: false


let nonBinary = /[^01]/;
// console.log(nonBinary.test("1100011110201110"));


// Repeating parts of a pattern

// console.log(/'\d+'/.test("'123'")); // true
// console.log(/'\d+'/.test("''")); // false
// console.log(/'\d*'/.test("'123'")); // true
// console.log(/'\d*'/.test("''")); // true
// console.log(/'\d*'/.test("'a'")); // false


// Grouping subexpressions
let cartoonCrying = /boo+(hoo+)+/i;
// console.log(cartoonCrying.test("Boooohoooohooooooooo"));

// Matches and groups
let match = /\d+/.exec("one two 100");
console.log(match);
// console.log(match.index);
// console.log("one two 100".match(/\d+/));

let quotedText = /'([^']*)'/;
// console.log(quotedText.exec("she said 'hello'"));


// Matches and Grouping 
// console.log(/(?:na)+/.exec("bananananansnanana"));

// console.log();

function getDate(string) {
  let [_, month, day, year] =
    /(\d{1,2})-(\d{1,2})-(\d{4})/.exec(string);
    console.log("Date: ", day);
  return new Date(year, month - 1, day);
}

// console.log(getDate("1-30-2003"));
// → Thu Jan 30 2003 00:00:00 GMT+0100 (CET)

// Choice patterns
let animalCount = /^\d+ (pig|cow|chicken)s?$/;
console.log(animalCount.test("15 pigs"));
console.log(animalCount.test("20 chicken"));
console.log(animalCount.test("10 pugs"));


// Shortcuts
/*
/abc/   - A sequence of charcters
/[abc]/ - Any character from a set of characters
/[^abc] - Any character not in the set of characters/
/[0-9]/ - Any character in the rabge of characters
/x+/    - One or more occurence of the pattern x
/x+?/   - One or more occurence, nongreedy
/x?/    - Zero or one occurence
/x{2,4}/- Two to four occurence of x
/(abc)/ - A group
/a|b|c/ - Any of the several patterns
/\d/    - Any digit character
/\w/    - Any alphanumeric character
/\s/    - Any whitespace character
/./     - Any character except newline
/\p{L}/u- Any letter character
/^/     - Start of input
/$/     - End of input
/(?=a)/ - A look-ahead test
/x*/  /*  - Zero or more occurences
*/


// Problems
// The regular expression should only match strings containing the pattern
/*
car and cat

pop and prop

ferret, ferry, and ferrari

Any word ending in ious

A whitespace character followed by a period, comma, colon, or semicolon

A word longer than six letters

A word without the letter e (or E)
*/
// Fill in the regular expressions

verify(/ca[rt]/,
       ["my car", "bad cats"],
       ["camper", "high art"]);

verify(/pr?op/,
       ["pop culture", "mad props"],
       ["plop", "prrrop"]);

verify(/ferr(et|(y)|ari)/,
       ["ferret", "ferry", "ferrari"],
       ["ferrum", "transfer A"]);

verify(/\b[\w]*ious\b/,
       ["how delicious", "spacious room"],
       ["ruinous", "consciousness"]);

verify(/\s[,.:;]/,
       ["bad punctuation ."],
       ["escape the period"]);

verify(/\w{6,}/,
       ["Siebentausenddreihundertzweiundzwanzig"],
       ["no", "three small words"]);

verify(/[^eE\w]+/ugi,
       ["red platypus", "wobbling nest"],
       ["earth bed", "bedrøvet abe", "BEET"]);


function verify(regexp, yes, no) {
  // Ignore unfinished exercises
  if (regexp.source == "...") return;
  for (let str of yes) if (!regexp.test(str)) {
    console.log(`Failure to match '${str}'`);
  }
  for (let str of no) if (regexp.test(str)) {
    console.log(`Unexpected match for '${str}'`);
  }
}





