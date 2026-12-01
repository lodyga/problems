class Solution {
   /**
    * Time complexity: O(n*m)
    *     n: emails len
    *     m: avg email len
    * Auxiliary space complexity: O(n*m)
    * Tags:
    *     DS: hash set
    *     A: iteration
    * @param {string[]}
    * @return {number}
    */
   numUniqueEmails(emails) {
      const cleanEmails = new Set();

      for (const email of emails) {
         const [localName, domain] = email.split('@');
         const localPrefix = [];

         for (const letter of localName) {

            if (letter === '.') {
               continue;
            }
            else if (letter === '+') {
               break;
            }
            else {
               localPrefix.push(letter);
            }
         }

         cleanEmails.add(localPrefix.join('') + '@' + domain);
      }

      return cleanEmails.size;
   }
}


class Solution {
   /**
    * Time complexity: O(n*m)
    *     n: emails len
    *     m: avg email len
    * Auxiliary space complexity: O(n*m)
    * Tags:
    *     DS: hash set
    *     A: iteration, regex
    * @param {string[]}
    * @return {number}
    */
   numUniqueEmails = function (emails) {
      const clean_emails = new Set();

      for (const email of emails) {
         let [name, domain] = email.split('@');

         // remove "." from the name
         name = name.replace(/\./g, '');

         // remove all after "+" in the name
         name = name.match(/(\w+)(\+?)/)[1]

         clean_emails.add(name + '@' + domain);
      }

      return clean_emails.size;
   }
}


const numUniqueEmails = new Solution().numUniqueEmails;
console.log(new Solution().numUniqueEmails(['test.email+alex@leetcode.com', 'test.e.mail+bob.cathy@leetcode.com', 'testemail+david@lee.tcode.com']) == 2)
console.log(new Solution().numUniqueEmails(['a@leetcode.com', 'b@leetcode.com', 'c@leetcode.com']) == 3)
console.log(new Solution().numUniqueEmails(['a@leetcode.com', 'b@leetcode.com', 'c@leetcode.com']) == 3)
