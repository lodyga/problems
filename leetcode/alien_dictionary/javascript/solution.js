class Solution {
   /**
    * Time complexity: O(V + E)
    *     V: unique letter count
    * Auxiliary space complexity: O(V + E)
    * Tags:
    *     DS: array
    *     A: multi-source DFS, topological sort with cycle detection
    *     Model: graph
    * @param {string[]} words
    * @return {string}
    */
   alienOrder(words) {
      const compareWords = (word1, word2) => {
         for (let idx = 0; idx < Math.max(word1.length, word2.length); idx++) {
            if (idx === word2.length) {
               return false;  // incorrect
            }
            else if (idx === word1.length) {
               return true;  // ok
            }
            else if (word1[idx] !== word2[idx]) {
               prevLetters.get(word2[idx]).push(word1[idx]);
               break;
            }

         }
         return true;
      };

      const dfs = (letter) => {
         const idx = letter.charCodeAt(0) - 'a'.charCodeAt(0);

         if (visited[idx] !== -1) {
            return Boolean(visited[idx]);
         }

         visited[idx] = 0;

         for (const prevLetter of prevLetters.get(letter))
            if (dfs(prevLetter) === false) {
               return false;
            }

         res.push(letter);
         visited[idx] = 1;
         return true;
      };

      const prevLetters = new Map();

      for (const word of words) {
         for (const letter of word) {
            if (!prevLetters.has(letter)) {
               prevLetters.set(letter, []);
            }
         }
      }

      for (let idx = 0; idx < words.length - 1; idx++) {
         if (compareWords(words[idx], words[idx + 1]) === false) {
            return "";
         }
      }

      // -1: not visited, 0: visited, 1: in path (detect a cycle)
      const visited = Array(26).fill(-1);
      const res = [];

      for (const letter of prevLetters.keys()) {
         if (dfs(letter) === false) {
            return "";
         }
      }

      return res.join("");
   }
}


const alienOrder = new Solution().alienOrder;
console.log(new Solution().alienOrder(["z", "x"]) === "zx")
console.log(new Solution().alienOrder(["z", "o", "z"]) === "")
console.log(new Solution().alienOrder(["a", "ab", "bc", "c"]) === "abc")
console.log(new Solution().alienOrder(["wrt", "wrf", "er", "ett", "rftt"]) === "wertf")
console.log(new Solution().alienOrder(["hrn", "hrf", "er", "enn", "rfnn"]) === "hernf")
console.log(new Solution().alienOrder(["abc", "bcd", "cde"]) === "abcde")
console.log(new Solution().alienOrder(["wrtkj", "wrt"]) === "")
