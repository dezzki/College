# Practical 10 – Ethical Considerations in Data Privacy

**Course:** Data Privacy (DSE 3) · **Submitted for:** Practical Questions 8, 9, 10

## 1. The balance between privacy and security

Privacy and security are often shown as opposites, but they actually need each other. Security means keeping data safe from attackers. Privacy means giving people control over their own data. A system can be extremely secure and still violate privacy, for example a government database that securely stores everyone's location history without their consent. On the other hand, privacy without security is meaningless, because if data leaks, the person has no control left anyway.

The real question is where to draw the line. After big terrorist attacks, governments argue that they need access to everyone's messages and call records to stop the next attack. This sounds reasonable until you realise that the same surveillance can be used to target journalists, activists, or political opponents. The usual answer is proportionality: surveillance should be:
- targeted at specific risks, not everyone at once
- time-limited, not permanent
- reviewed by an independent authority, not run secretly
- disclosed to the public, so people can debate it

In my view, security measures fail ethically when they treat every citizen as a suspect by default. A society that gives up privacy for safety often ends up with neither.

## 2. Impact of data collection on marginalized communities

Data collection does not hurt everyone equally. People from marginalized communities, such as low-income groups, religious or caste minorities, and disabled persons, face higher risks from the same systems.

A few concrete examples:

- **Biased algorithms:** if an AI model is trained on past loan approvals, and those approvals were biased against a community, the model simply repeats the bias. It looks neutral but is actually unfair.
- **Targeted scams and fraud:** people with less digital literacy receive fake messages that look like official bank or government notices. A phone number collected legally by one service can end up in an illegal database used against them.
- **Facial recognition:** studies have repeatedly shown identity systems working worse on darker skin tones and on women. A system meant to identify people fails the very people it is supposed to serve.
- **Price discrimination:** apps already show different prices to different users based on location and past behaviour. A customer from a poorer area may pay more for the same product without knowing.

The ethical problem is that marginalized groups are usually the ones with the least power to complain, the least knowledge of their rights, and the least ability to remove themselves from these systems. A privacy policy written in dense legal English means nothing to someone who can barely read it.

What should be done:
- test systems on diverse data before launch, not after problems appear
- provide privacy notices in simple language and in local languages
- let people opt out of algorithmic decisions and talk to a human
- regulate how law enforcement and advertising networks collect data, since these affect vulnerable people most

## 3. The role of data ethics in technology development

Data ethics is the habit of asking "should we do this?" before asking "can we do this?". During development, teams are under pressure to ship features, collect more data, and grow engagement. Ethics forces a pause.

Ethical questions a development team should ask at each stage:

- **Collection:** do we actually need this data, or are we collecting it because it is easy?
- **Use:** could this data harm anyone if it leaks, or if used for a different purpose later?
- **Design:** are we building for everyone, or only for the easiest, most profitable user group?
- **Transparency:** can a normal user understand what we do with their data from our screens and notices?
- **Accountability:** if something goes wrong, is there a named person who answers for it?

Some useful habits from ethics frameworks:

- **Data minimization by default:** ship the feature with the smallest possible data footprint and only broaden it with justification.
- **Privacy impact assessments:** before building something new, write down what data will be used, who can see it, and what happens on a breach.
- **Ethics review for algorithms:** do not release automated decisions about people (loans, jobs, admissions) without a documented fairness check.
- **Dedicated ethics role:** even in a startup, one person should own the "is this okay?" question, otherwise nobody does.

Data ethics is not about slowing down development. It is about avoiding the catastrophe later. Fixing a data scandal after launch costs more, in money and trust, than asking the question before building. For a student of computer science, this matters personally, because most of the products we will build will handle other people's data.

## Conclusion

Privacy, security, fairness and ethics are not separate subjects. They are the same subject looked at from different angles. The safest approach is to assume the worst: assume the data will leak, assume the algorithm will be biased, assume the notice will not be read, and design so that harm stays small even when those things happen. That assumption protects both the user and the developer.