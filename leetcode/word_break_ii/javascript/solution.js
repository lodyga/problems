class Solution2 {
   /**
    * Time complexity: O(n2^n)
    * Auxiliary space complexity: O(n)
    * Tags:
    *     DS: list
    *     A: backtracking
    * @param {string} text
    * @param {string[]} words
    * @return {string[]}
    */
   wordBreak(text, words) {
      const backtrack = (idx) => {
         if (idx === text.length) {
            res.push(sentence.join(' '));
            return;
         }

         for (const word of words) {
            if (word === text.slice(idx, idx + word.length)) {
               sentence.push(word);
               backtrack(idx + word.length);
               sentence.pop();
            }
         }
      };

      const sentence = [];
      const res = [];

      backtrack(0);
      return res;
   }
}


class Solution3 {
   /**
    * Time complexity: O(n2^n)
    * Auxiliary space complexity: O(n)
    * Tags:
    *     DS: list
    *     A: backtracking
    * @param {string} text
    * @param {string[]} words
    * @return {string[]}
    */
   wordBreak(text, words) {
      const backtrack = (start) => {
         if (start === text.length) {
            res.push(sentence.join(' '));
            return;
         }
         else if (start > text.length) {
            return;
         }

         for (let end = start + 1; end < text.length + 1; end++) {
            const word = text.slice(start, end);

            if (wordSet.has(word)) {
               sentence.push(word);
               backtrack(end);
               sentence.pop();
            }
         }
      };

      const sentence = [];
      const res = [];
      const wordSet = new Set(words)

      backtrack(0);
      return res;
   }
}


class Solution {
   /**
    * Time complexity: O(n2^n)
    * Auxiliary space complexity: O(n)
    * Tags:
    *     DS: list
    *     A: backtracking
    * @param {string} text
    * @param {string[]} words
    * @return {string[]}
    */
   wordBreak(text, words) {
      const backtrack = (start) => {
         if (start === text.length) {
            return [""];
         }
         else if (memo[start] !== -1) {
            return memo[start];
         }

         const res = [];

         for (let end = start + 1; end < text.length + 1; end++) {
            const word = text.slice(start, end);

            if (wordSet.has(word)) {
               const strs = backtrack(end);

               for (const substr of strs) {
                  let sentence = word;
                  if (substr) {
                     sentence += " " + substr;
                  }
                  res.push(sentence);
               }
            }
         }

         memo[start] = res;
         return res;
      };

      const wordSet = new Set(words);
      // res starting at index
      const memo = Array(text.length).fill(-1);

      return backtrack(0);
   }
}


class TrieNode {
   constructor() {
      this.letters = new Map();
      this.isWord = false;
   }
}


class Trie {
   constructor() {
      this.root = new TrieNode();
   }

   /**
    * Add word to trie.
    * @param {string} word 
    * @returns {void}
    */
   add(word) {
      let node = this.root;  //const
      for (const letter of word) {
         if (!node.letters.has(letter)) {
            node.letters.set(letter, new TrieNode());
         }
         node = node.letters.get(letter);
      }
      node.isWord = true;
   }

   /**
    * Look up word in trie;
    * @param {string} word 
    * @returns {boolean}
    */
   has(word) {
      let node = this.root;
      for (const letter of word) {
         if (node.letters.has(letter)) {
            node = node.letters.get(letter);
         } else {
            return false
         }
      }
      return node.isWord
   }
}


class Solution4 {
   /**
    * Time complexity: O(n2^n)
    * Auxiliary space complexity: O(n)
    * Tags: backtracking
    * @param {string} text
    * @param {string[]} wordList
    * @return {string[]}
    */
   wordBreak(text, wordList) {
      const words = new Set(wordList);
      const sentence = [];
      const res = [];
      let wordLength = 0;

      const wordTrie = new Trie();
      for (const word of words) {
         wordTrie.add(word);
         wordLength = Math.max(wordLength, word.length);
      }

      const dfs = (idx) => {
         if (idx === text.length) {
            res.push(sentence.join(' '));
            return
         }
         for (let right = idx; right < Math.min(text.length, idx + wordLength); right++) {
            const word = text.slice(idx, right + 1);

            if (wordTrie.has(word)) {
               sentence.push(word);
               dfs(idx + word.length);
               sentence.pop();
            }
         }
      }

      dfs(0);
      return res;
   }
}


const wordBreak = new Solution().wordBreak;
console.log(new Solution().wordBreak('catsanddog', ['cat', 'cats', 'and', 'sand', 'dog']).sort().toString() === ['cats and dog', 'cat sand dog'].sort().toString())
console.log(new Solution().wordBreak('pineapplepenapple', ['apple', 'pen', 'applepen', 'pine', 'pineapple']).sort().toString() === ['pine apple pen apple', 'pineapple pen apple', 'pine applepen apple'].sort().toString())
console.log(new Solution().wordBreak('catsandog', ['cats', 'dog', 'sand', 'and', 'cat']).sort().toString() === [].sort().toString())
