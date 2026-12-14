# Design Compressed String Iterator
https://neetcode.io/solutions/design-compressed-string-iterator
https://leetcode.com/problems/design-compressed-string-iterator

<p><mark data-md-highlight="">Design</mark> and implement a data structure for a <mark data-md-highlight="">compressed string iterator</mark>. The given <mark data-md-highlight="">compressed string</mark> will be in the form of each letter followed by a positive integer representing the number of this letter existing in the original un<mark data-md-highlight="">compressed string</mark>.</p>

<p>Implement the&nbsp;<mark data-md-highlight="">String</mark><mark data-md-highlight="">Iterator</mark> class:</p>

<ul> <li><code>next()</code>&nbsp;Returns <strong>the next character</strong> if the original <mark data-md-highlight="">string</mark> still has un<mark data-md-highlight="">compressed</mark> characters, otherwise returns a <strong>white space</strong>.</li> <li><code>hasNext()</code>&nbsp;Returns true if&nbsp;there is any letter needs to be un<mark data-md-highlight="">compressed</mark> in the original <mark data-md-highlight="">string</mark>, otherwise returns <code>false</code>.</li> </ul>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul> <li><code>1 &lt;=&nbsp;<mark data-md-highlight="">compressed</mark><mark data-md-highlight="">String</mark>.length &lt;= 1000</code></li> <li><code><mark data-md-highlight="">compressed</mark><mark data-md-highlight="">String</mark></code> consists of lower-case an upper-case English letters and digits.</li> <li>The number of a single character repetitions in&nbsp;<code><mark data-md-highlight="">compressed</mark><mark data-md-highlight="">String</mark></code> is in the range <code>[1, 10^9]</code></li> <li>At most <code>100</code> calls will be made to <code>next</code> and <code>hasNext</code>.</li> </ul>
