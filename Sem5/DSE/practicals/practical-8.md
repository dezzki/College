# Practical 8 – Data Privacy Audit of an Organization

**Course:** Data Privacy (DSE 3) · **Submitted for:** Practical Questions 8, 9, 10

## Organization chosen for the audit

For this audit I picked **ShopEasy**, a small online retail store that sells clothes and electronics to customers across Delhi-NCR. It has a website, a mobile app, and about 15 employees. Customers create accounts, order products, and pay online, which means the company collects a fair amount of personal data.

## 1. What data does the organization collect?

- Customer details: name, phone number, email, home address, date of birth (for offers)
- Payment details: card information is processed by a third-party gateway, so the store only sees the last four digits
- Order history: purchase dates, items bought, amounts paid
- Website behaviour: pages viewed, time spent, items added to cart
- Employee data: IDs, salary records, attendance

## 2. Where is the data stored?

- Customer data sits in a MySQL database on a cloud server (AWS)
- There is also a spreadsheet on a shared company laptop with customer phone numbers and email addresses, used by the marketing person
- Old order backups are kept on an external hard drive in the office store room
- WhatsApp groups are used casually to discuss customer complaints, and some customer details get shared in those chats by mistake at times

## 3. Vulnerabilities identified

- **Weak passwords:** several employees use simple passwords like their name and birth year, and none of them use two-factor authentication
- **Shared laptop spreadsheet:** the marketing spreadsheet with customer numbers and emails is not password protected and every employee can access the laptop
- **No encryption at rest:** the database is not encrypted, so if the hard drive or the backup is stolen, all customer data can be read directly
- **Old backups lying around:** the external hard drive has no lock and sits in an open store room; nobody knows what is on it or when it was last cleaned up
- **No access control:** any employee who works in the office can log in to the database with a common admin account; there are no separate roles
- **WhatsApp leaks:** customer details slip into casual chats, which customers never agreed to
- **No consent records:** the website collects emails for newsletters with a pre-ticked checkbox, and there is no clear privacy policy on the app

## 4. Risks from these weaknesses

- A stolen laptop or hard drive exposes names, phone numbers, emails and addresses of every customer, which can be used for fraud and spam
- Weak passwords make it easy for an attacker to break into the admin account and change prices, steal orders, or download the whole database
- The pre-ticked consent box violates data protection rules and can get the company fined
- Leaks through WhatsApp damage customer trust and are impossible to track
- Since payments go through a gateway, cards are the lowest risk, but the rest of the data is exposed without much effort

## 5. Suggested fixes

- Give every employee their own login with individual permissions: only the owner and the accountant need full access
- Turn on two-factor authentication for the admin account and for all email accounts
- Encrypt the database and the backups
- Password-protect the marketing spreadsheet and stop sharing customer details on WhatsApp
- Replace the pre-ticked checkbox with an explicit opt-in, and add a proper privacy policy
- Schedule backups to be deleted after two years and keep the hard drive in a lockable cabinet
- Do a basic data inventory every six months to check what data exists and who can reach it

## Conclusion

ShopEasy collects standard retail data but protects it like a small startup with almost no controls. The short-term fixes (passwords, roles, encryption, consent) are cheap and can be done within a month. If they are ignored, a single stolen laptop could leak thousands of customers' details and put the business in legal trouble under the DPDP Act.