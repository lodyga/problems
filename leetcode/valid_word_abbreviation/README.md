# Valid Word Abbreviation

https://neetcode.io/problems/valid-word-abbreviation

<p>A string can be <strong>abbreviated</strong> by replacing any number of <strong>non-adjacent</strong>, <strong>non-empty</strong> substrings with their lengths. The lengths <strong>should not</strong> have leading zeros.</p>

<p>For example, a string such as <code>"substitution"</code> could be abbreviated as (but not limited to):</p>

<ul> <li><code>"s10n"</code> (<code>"s <u>ubstitutio</u> n"</code>)</li> <li><code>"sub4u4"</code> (<code>"sub <u>stit</u> u <u>tion</u>"</code>)</li> <li><code>"12"</code> (<code>"<u>substitution</u>"</code>)</li> <li><code>"su3i1u2on"</code> (<code>"su <u>bst</u> i <u>t</u> u <u>ti</u> on"</code>)</li> <li><code>"substitution"</code> (no substrings replaced)</li> </ul>

<p>The following are <strong>not <mark data-md-highlight="">valid</mark></strong> <mark data-md-highlight="">abbreviation</mark>s:</p>

<ul> <li><code>"s55n"</code> (<code>"s <u>ubsti</u> <u>tutio</u> n"</code>, the replaced substrings are adjacent)</li> <li><code>"s010n"</code> (has leading zeros)</li> <li><code>"s0ubstitution"</code> (replaces an empty substring)</li> </ul>

<p>Given a string <code><mark data-md-highlight="">word</mark></code> and an <mark data-md-highlight="">abbreviation</mark> <code>abbr</code>, return <em>whether the string <strong>matches</strong> the given <mark data-md-highlight="">abbreviation</mark></em>.</p>

<p>A <strong>substring</strong> is a contiguous <strong>non-empty</strong> sequence of characters within a string.</p>

<p>&nbsp;</p> <p><strong>Constraints:</strong></p>

<ul> <li><code>1 &lt;= <mark data-md-highlight="">word</mark>.length &lt;= 20</code></li> <li><code><mark data-md-highlight="">word</mark></code> consists of only lowercase English letters.</li> <li><code>1 &lt;= abbr.length &lt;= 10</code></li> <li><code>abbr</code> consists of lowercase English letters and digits.</li> <li>All the integers in <code>abbr</code> will fit in a 32-bit integer.</li> </ul>
