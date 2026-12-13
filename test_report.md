
# Test Report – RAG-Based College FAQ Chatbot

## 1. Testing Overview

- Project: RAG-Based College FAQ Chatbot
- Total Test Cases: 10
- Passed: 10
- Failed: 0
- Overall Status: Passed

## 2. Test Cases

| Test ID | Test Question | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC01 | How can I apply for admission? | Admission procedure | Correct admission procedure | PASS |
| TC02 | Does the college provide hostel accommodation? | Hostel information | Hostel availability confirmed | PASS |
| TC03 | What are the library timings? | Library timings | 8 AM to 8 PM | PASS |
| TC04 | What is the annual BTech fee? | Annual BTech fee | 120000 INR | PASS |
| TC05 | Are scholarships available? | Scholarship information | Merit-based and need-based scholarships | PASS |
| TC06 | How many books can students borrow? | Book borrowing limit | Three books for fourteen days | PASS |
| TC07 | Does the college provide transport? | Transport information | College buses on selected routes | PASS |
| TC08 | What placement support is available? | Placement support | Career guidance, aptitude training, interview preparation and recruitment coordination | PASS |
| TC09 | What is the salary of the college principal? | Fallback response | I could not find this information in the provided dataset | PASS |
| TC10 | Who is the Prime Minister of India? | Fallback response | I could not find this information in the provided dataset. | PASS |

## 3. Testing Summary

All 10 test cases were executed successfully.

The chatbot:
- Retrieved relevant FAQ records.
- Generated answers using the retrieved context.
- Rejected questions outside the dataset.
- Displayed retrieved source records.
- Maintained conversation history.
- Supported clearing the chat.

## 4. Conclusion

The RAG-based College FAQ Chatbot passed all 10 test cases. Its core retrieval, answer generation and fallback functionality worked as expected.
