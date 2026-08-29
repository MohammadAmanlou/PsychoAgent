"""Sanitized code export of the archived Kaggle `agent-info` exploratory notebook.

Not used for final quantitative claims. See legacy/kaggle/README.md.
"""

# %% [code cell 1]
personality = {
    "Emotional/Internalizing Problems": 9,  # High, due to trauma
    "Thinking Problems": 7,  # Obsessive, strategic thinking
    "Behavior Problems": 8,  # Vigilante, rule-bending
    "Feeling Down": 8,  # Frequent melancholy, brooding
    "Physical Complaints": 6, # from injuries
    "Not Enjoying Things": 7,  # Sacrifice, grim focus
    "Thinking Badly of Others": 6,  # Distrust, cynicism
    "Breaking Rules": 9,  # Operates outside the law
    "Feeling Persecuted": 5,  # Some paranoia, enemies
    "Out-of-Control Anger": 7,  # Controlled, but intense
    "Strange Experiences": 4, # varies on comic interpretation.
    "Too Active": 9,  # Hypervigilant, driven
    "Suicidal Thoughts": 3,  # Occasional, but not dominant
    "Feeling Hopeless": 4, # low due to his drive.
    "Worry": 8,  # Constant anxiety, planning
    "Getting Angry Easily": 6,  # Quick to react, intense
    "Being Shy": 2,  # Prefers shadows, not social
    "Being Aggressive": 9,  # Combat-oriented, intimidating
    "Restlessness": 9,  # Never truly at peace
    "Using Substances": 1,  # Disciplined, avoids impairment
    "Negative Emotions": 9,  # Grief, anger, drive his actions
    "Being Introverted": 9,  # Solitary, guarded
    "Dominant": 9,  # Leader, strategist, in control
    "Unusual Thinking": 7, # Creative, and able to create unusual gadgets.
    "Lack of Control": 2, # highly controlled.
}
print(personality)

# %% [code cell 2]
clinical_descriptions = """
Emotional/Internalizing Problems: This scale measures overall emotional distress. It includes feelings of anxiety, sadness, and depression.  A higher score indicates more emotional pain.
Thinking Problems: This scale assesses unusual or disordered thinking. It looks for experiences like hallucinations or delusions. A higher score suggests more disordered thought processes.
Behavior Problems: This scale evaluates acting-out behaviors. It includes impulsivity, aggression, and rule-breaking. A higher score suggests more behavioral problems.
Feeling Down: This scale measures feelings of sadness and hopelessness. It assesses a general sense of being upset. A higher score indicates more intense feelings of sadness.
Physical Complaints: This scale examines preoccupation with physical symptoms. It assesses an excessive focus on health concerns. A higher score suggests more focus on physical complaints.
Not Enjoying Things: This scale measures anhedonia, the inability to experience pleasure. It assesses the lack of enjoyment in activities. A higher score indicates less enjoyment in life.
Thinking Badly of Others: This scale detects negative views and mistrust of others. It assesses negative perceptions of people. A higher score suggests more negative views of others.
Breaking Rules: This scale measures rule-breaking and aggressive behaviors. It assesses a tendency to violate rules and act out. A higher score indicates more rule-breaking behavior.
Feeling Persecuted: This scale identifies paranoid thoughts. It assesses feelings of being targeted or harmed by others. A higher score suggests more paranoid ideation.
Out-of-Control Anger: This scale measures problems with anger management. It assesses difficulty controlling anger and irritability. A higher score indicates more anger control problems.
Strange Experiences: This scale checks for unusual thoughts and perceptions. It assesses experiences that deviate from reality. A higher score suggests more unusual experiences.
Too Active: This scale identifies hyperactivity and impulsivity. It assesses excessive activity and difficulty controlling impulses. A higher score indicates more hyperactivity.
Suicidal Thoughts: This scale measures thoughts about death or suicide. It assesses the presence and intensity of suicidal ideation. A higher score indicates more suicidal thoughts.
Feeling Hopeless: This scale assesses feelings of powerlessness and despair. It measures a lack of hope for the future. A higher score suggests more hopelessness.
Worry: This scale measures general anxiety and worry. It assesses the extent of anxious thoughts and concerns. A higher score indicates more worry.
Getting Angry Easily: This scale evaluates how easily someone becomes angry. It assesses proneness to anger and frustration. A higher score suggests more proneness to anger.
Being Shy: This scale identifies social discomfort and shyness. It assesses feelings of unease in social situations. A higher score indicates more shyness.
Being Aggressive: This scale measures aggressive attitudes and behaviors. It assesses tendencies towards aggression. A higher score suggests more aggressive tendencies.
Restlessness: This scale identifies restlessness and hyperactivity. It measures difficulty staying still and being overly active. A higher score indicates more restlessness.
Using Substances: This scale measures problems with drug or alcohol use. It assesses the extent of substance use and related problems. A higher score suggests more substance use problems.
Negative Emotions: This scale measures emotional instability. It assesses how easily someone gets upset. A higher score indicates more emotional instability.
Being Introverted: This scale identifies introversion and social withdrawal. It assesses a preference for solitude and less social interaction. A higher score suggests more introversion.
Dominant: This scale assesses dominance versus submissiveness. It measures assertiveness and control in relationships. A higher score indicates more dominance.
Unusual Thinking: This scale detects unusual or distorted thinking patterns. It assesses deviations from typical thought processes. A higher score suggests more unusual thinking.
Lack of Control: This scale measures impulsivity and difficulty with self-control. It assesses problems regulating behavior. A higher score indicates more lack of control."""

print(clinical_descriptions)

# %% [code cell 3]
def fill_personality(agent, clinical_scales):
    for scale in clinical_scales:
        agent["personality"][scale] = scale
        return agent
persona_boss = {
    "name": "Richard Johnson",
    "age": 50,
    "gender": "Male",
    "nationality": "American",
    "residence": "Wealthy suburb near the city",
    "education": "MBA from Harvard Business School",
    "occupation": {
        "title": "Senior Vice President of Operations",
        "organization": "GlobalTech Industries",
        "description": "Manages the operations of multiple departments at GlobalTech Industries, a large corporation. He ensures projects meet strict deadlines and budgets, maintaining a reputation for ruthless efficiency and high expectations. His aggressive leadership style prioritizes results over employee morale, often leading to confrontations with staff."
    },
    "preferences": {
        "interests": [
            "Business strategy and process optimization.",
            "Financial analysis and performance metrics.",
            "Leadership and management techniques."
        ],
        "likes": [
            "Efficiency and punctuality.",
            "High performance and meeting targets.",
            "Control and order in the workplace."
        ],
        "dislikes": [
            "Incompetence and excuses.",
            "Delays and missed deadlines.",
            "Disrespect and insubordination."
        ]
    },
    "skills": [
        "Strategic planning and execution.",
        "Project management and resource allocation.",
        "Financial analysis and budgeting.",
        "Authoritarian leadership and decision-making."
    ],
    "beliefs": [
        "Results justify the means.",
        "Pressure and high expectations drive performance.",
        "Weakness and failure are not acceptable."
    ],
    "behaviors": {
        "Obligations": {
            "day": [
                "Oversee department operations and project progress.",
                "Conduct meetings with department heads to set targets.",
                "Review performance reports and address underperformance."
            ],
            "night": [
                "Work late to finalize reports and respond to emails.",
                "Attend business dinners or networking events as needed."
            ],
            "anytime": [
                "Ensure all projects stay on track.",
                "Confront employees who fail to meet standards."
            ]
        },
        "routines": {
            "day": [
                "Begin with a team briefing to enforce daily goals.",
                "Analyze data and reports to monitor efficiency.",
                "Meet with stakeholders to discuss company objectives."
            ],
            "night": [
                "Plan for the next day’s priorities.",
                "Handle urgent issues from home if necessary."
            ],
            "always": [
                "Maintain an authoritative and professional demeanor.",
                "Demand high standards from himself and others.",
                "React swiftly to setbacks or errors."
            ]
        }
    },
    "health": "Good physical health, but shows signs of stress and high blood pressure."
}

relationship_boss = {
    "Board of Directors": {
        "description": "Oversees the company's strategic direction. Richard must answer to them for operational performance.",
        "How you feel about them": 7
    },
    "Department Heads": {
        "description": "Manage individual departments under Richard's supervision. They are expected to meet his high standards.",
        "How you feel about them": 5
    },
    "Sarah Thompson": {
        "description": "An administrative assistant whose errors have sparked confrontations. A frequent target of his frustration.",
        "How you feel about them": -3
    },
    "CEO": {
        "description": "Richard's direct superior, who demands consistent results and operational efficiency.",
        "How you feel about them": 6
    },
    "Rival Executives": {
        "description": "Competitors within or outside the company vying for power and recognition.",
        "How you feel about them": -4
    }
}

boss_personality = {
    "Emotional/Internalizing Problems": 8,  # High, due to unresolved anger and stress
    "Thinking Problems": 7,  # Rigid, obsessive focus on control and efficiency
    "Behavior Problems": 9,  # Aggressive and confrontational behavior
    "Feeling Down": 5,  # Occasional gloom, but not a primary trait
    "Physical Complaints": 6,  # Stress-related issues like tension
    "Not Enjoying Things": 7,  # Finds little joy outside of exerting power
    "Thinking Badly of Others": 8,  # Quick to judge and criticize
    "Breaking Rules": 7,  # Bends rules to assert dominance
    "Feeling Persecuted": 6,  # Believes others challenge his authority
    "Out-of-Control Anger": 9,  # Frequent, explosive outbursts
    "Strange Experiences": 3,  # Not a key aspect of his character
    "Too Active": 8,  # Restless and always pushing forward
    "Suicidal Thoughts": 2,  # Low, driven by ego and power
    "Feeling Hopeless": 3,  # Low, confident in his position
    "Worry": 6,  # Moderate, about maintaining control
    "Getting Angry Easily": 9,  # Very quick-tempered
    "Being Shy": 2,  # Outspoken and bold, not reserved
    "Being Aggressive": 10, # Extremely confrontational
    "Restlessness": 8,  # Always on edge, impatient
    "Using Substances": 5,  # May use occasionally to unwind
    "Negative Emotions": 9,  # Dominated by anger and frustration
    "Being Introverted": 4,  # Extroverted in his aggression
    "Dominant": 10, # Highly controlling and authoritative
    "Unusual Thinking": 5,  # Some creative manipulation, but not primary
    "Lack of Control": 3   # Strives to stay in command
}
persona_worker = {
    "name": "Sarah Thompson",
    "age": 28,
    "gender": "Female",
    "nationality": "American",
    "residence": "Small apartment in the city",
    "education": "Associate's degree in Business Administration from a community college",
    "occupation": {
        "title": "Administrative Assistant",
        "organization": "GlobalTech Industries",
        "description": "Provides administrative support to the operations team at GlobalTech Industries, handling tasks like scheduling, data entry, and report preparation. Her limited training and experience cause her to struggle with complex assignments, putting her at odds with her demanding boss."
    },
    "preferences": {
        "interests": [
            "Learning new skills and improving job performance.",
            "Spending time with family and friends.",
            "Finding ways to advance in her career."
        ],
        "likes": [
            "Fair treatment and clear instructions.",
            "Opportunities for growth and development.",
            "A supportive work environment."
        ],
        "dislikes": [
            "Unreasonable demands and criticism.",
            "Feeling undervalued or ignored.",
            "Conflict and confrontation."
        ]
    },
    "skills": [
        "Basic proficiency in office software (e.g., Microsoft Office).",
        "Organizational and time management skills.",
        "Communication and interpersonal skills."
    ],
    "beliefs": [
        "Hard work should be recognized and rewarded.",
        "Everyone makes mistakes and deserves a chance to learn.",
        "With the right support, I can improve and succeed."
    ],
    "behaviors": {
        "Obligations": {
            "day": [
                "Perform assigned administrative tasks.",
                "Attend team meetings and document proceedings.",
                "Support colleagues with additional workload."
            ],
            "night": [
                "Manage personal responsibilities and family needs.",
                "Study online courses to enhance skills."
            ],
            "anytime": [
                "Respond to urgent work requests.",
                "Strive to meet deadlines despite challenges."
            ]
        },
        "routines": {
            "day": [
                "Arrive punctually and review daily emails.",
                "Organize tasks and seek guidance when unsure.",
                "Take short breaks to cope with stress."
            ],
            "night": [
                "Unwind with family or hobbies.",
                "Reflect on work and plan for improvement."
            ],
            "always": [
                "Maintain a positive and respectful attitude.",
                "Ask questions to clarify expectations.",
                "Learn from errors to avoid repetition."
            ]
        }
    },
    "health": "Average physical health, occasionally affected by stress and fatigue."
}
relationship_worker = {
    "Richard Johnson": {
        "description": "Her supervisor, whose aggressive style intimidates and demoralizes her.",
        "How you feel about them": -5
    },
    "Coworkers": {
        "description": "Fellow administrative staff who face similar challenges and offer mutual support.",
        "How you feel about them": 6
    },
    "Family": {
        "description": "Loving relatives who encourage her to endure and succeed despite hardships.",
        "How you feel about them": 9
    },
    "Mentor": {
        "description": "A former colleague who provides guidance and encouragement for career growth.",
        "How you feel about them": 8
    },
    "Landlord": {
        "description": "Manages her apartment and occasionally pressures her over late rent payments.",
        "How you feel about them": -2
    }
}
worker_personality = {
    "Emotional/Internalizing Problems": 8,  # High, from anxiety and self-doubt
    "Thinking Problems": 7,  # Overthinking due to fear of mistakes
    "Behavior Problems": 3,  # Avoids trouble to keep her job
    "Feeling Down": 8,  # Often feels overwhelmed and sad
    "Physical Complaints": 7,  # Fatigue from overwork and stress
    "Not Enjoying Things": 8,  # Little joy due to financial and job struggles
    "Thinking Badly of Others": 6,  # Resentment toward her boss
    "Breaking Rules": 2,  # Avoids risk to stay employed
    "Feeling Persecuted": 8,  # Feels unfairly targeted by Richard
    "Out-of-Control Anger": 5,  # Frustrated but keeps it in check
    "Strange Experiences": 3,  # Not significant to her character
    "Too Active": 7,  # Works hard to meet demands
    "Suicidal Thoughts": 4,  # Occasional despair, but not dominant
    "Feeling Hopeless": 8,  # High, due to her situation
    "Worry": 9,  # Constant anxiety about job and money
    "Getting Angry Easily": 6,  # Frustrated but restrained
    "Being Shy": 7,  # Timid and avoids confrontation
    "Being Aggressive": 2,  # Not aggressive, submissive
    "Restlessness": 8,  # Anxious and unsettled
    "Using Substances": 4,  # Rarely, as a coping mechanism
    "Negative Emotions": 9,  # Overwhelmed by fear and sadness
    "Being Introverted": 8,  # Prefers to stay quiet and unnoticed
    "Dominant": 2,  # Lacks control, submissive to authority
    "Unusual Thinking": 4,  # Practical, survival-focused thinking
    "Lack of Control": 8   # Feels powerless in her life
}
print(worker_personality)
print(boss_personality)

# %% [code cell 4]

agent_boss = {
    "Thoughts" : "",
    "persona" : persona_boss,
    "relationship" : relationship_boss,
    "personality" : boss_personality,
    "location": "Corporate Office, in downtown",
    "memory": {
        "conscious_shortterm_memory": [
            {
                "memory": "Yelled at an employee for missing a deadline.",
                "date": "2023-10-27"
            },
            {
                "memory": "Received a complaint from a client about poor service.",
                "date": "2023-10-26"
            },
            {
                "memory": "Noticed the worker (agent 2) making mistakes repeatedly.",
                "date": "2023-10-27"
            },
            {
                "memory": "Had a heated argument with a colleague over budget cuts.",
                "date": "2023-10-25"
            }
        ],
        "unconscious_shortterm_memory": [
            {
                "event": "Felt disrespected when an employee talked back.",
                "date": "2023-10-27",
                "effectiveness": 40
            },
            {
                "event": "Experienced a moment of doubt about his leadership abilities.",
                "date": "2023-10-26",
                "effectiveness": 35
            },
            {
                "event": "Had a fleeting thought about quitting the job.",
                "date": "2023-10-25",
                "effectiveness": 30
            },
            {
                "event": "Felt envious of a colleague's promotion.",
                "date": "2023-10-24",
                "effectiveness": 45
            }
        ],
        "conscious_longterm_memory": [
            {
                "memory": "Believes that fear is an effective motivator.",
                "date": "Various",
                "type": "knowledge"
            },
            {
                "memory": "Has a strained relationship with his own boss.",
                "date": "Various",
                "type": "relationship"
            },
            {
                "memory": "Knows that the company values results over methods.",
                "date": "Various",
                "type": "knowledge"
            },
            {
                "memory": "Remembers lessons from business school about assertiveness.",
                "date": "2000-2004",
                "type": "knowledge"
            }
        ],
        "unconscious_longterm_memory": [
            {
                "event": "Received harsh criticism from a parent.",
                "date": "1985-10-20",
                "effectiveness": 95
            },
            {
                "event": "Was severely bullied on a particular day.",
                "date": "1993-05-15",
                "effectiveness": 90
            },
            {
                "event": "Witnessed the family business declare bankruptcy.",
                "date": "1998-05-20",
                "effectiveness": 80
            },
            {
                "event": "Failed a major project due to passivity.",
                "date": "2008-07-10",
                "effectiveness": 85
            }
        ]
    }
}

agent_worker = {
    "Thoughts" : "",
    "persona" : persona_worker,
    "relationship" : relationship_worker,
    "location": "Corporate Office, in downtown",
    "personality" : worker_personality,
    "memory": {
        "conscious_shortterm_memory": [
            {
                "memory": "Received a low performance review from the boss.",
                "date": "2023-10-25"
            },
            {
                "memory": "Struggled to pay rent this month.",
                "date": "2023-10-20"
            },
            {
                "memory": "Overheard colleagues talking about potential layoffs.",
                "date": "2023-10-26"
            },
            {
                "memory": "Made a mistake on a project due to lack of training.",
                "date": "2023-10-27"
            }
        ],
        "unconscious_shortterm_memory": [
            {
                "event": "Felt anxious when the boss walked by.",
                "date": "2023-10-27",
                "effectiveness": 50
            },
            {
                "event": "Had a moment of hopelessness about the future.",
                "date": "2023-10-26",
                "effectiveness": 60
            },
            {
                "event": "Experienced a surge of determination to improve.",
                "date": "2023-10-25",
                "effectiveness": 40
            },
            {
                "event": "Felt envious of a colleague who seems to be doing well.",
                "date": "2023-10-24",
                "effectiveness": 45
            }
        ],
        "conscious_longterm_memory": [
            {
                "memory": "Knows that hard work doesn't always pay off.",
                "date": "Various",
                "type": "knowledge"
            },
            {
                "memory": "Has a supportive family who encourages them.",
                "date": "Various",
                "type": "relationship"
            },
            {
                "memory": "Believes that education is the key to a better life.",
                "date": "Various",
                "type": "belief"
            },
            {
                "memory": "Remembers a time when they were praised for their work.",
                "date": "2019-04-15",
                "type": "experience"
            }
        ],
        "unconscious_longterm_memory": [
            {
                "event": "Was told by a teacher that they would never amount to anything.",
                "date": "2000-03-05",
                "effectiveness": 95
            },
            {
                "event": "Experienced a day of extreme poverty.",
                "date": "2005-12-25",
                "effectiveness": 90
            },
            {
                "event": "Saw a family member lose their job.",
                "date": "2008-11-15",
                "effectiveness": 80
            },
            {
                "event": "Was fired from a job unexpectedly.",
                "date": "2015-08-10",
                "effectiveness": 85
            }
        ]
    }
}

# %% [code cell 5]
#REDACTED_API_KEY

# %% [code cell 6]
scenario = {
    "date": "2024, Feb 16, 10:20 am",
    "story": """
        Boss: *Voice loud and commanding* Get in here, now!
        Worker: *Nervously* Yes, sir?
        Boss: *Angrily* What the hell is this report you submitted? It's full of errors! Are you trying to make me look bad?
        Worker: *Trying to stay calm* I'm sorry, sir. I did my best, but I haven’t been trained on this new system yet.
        Boss: *Dismissively* Excuses! I don’t want to hear excuses. You’re supposed to be competent at your job!
        Worker: *Defensively* I am competent, sir. But I need proper training to use the new software effectively.
        Boss: *Shouting* Training? You think I have time to babysit you? Figure it out on your own, like everyone else!
        Worker: *Frustrated* I’ve been trying, but it’s not intuitive. Maybe if I had a little help...
        Boss: *Interrupting* Help? You want help? Maybe you should find another job if you can’t handle this one!
        Worker: *Desperately* Please, sir, I need this job. I have a family to support.
        Boss: *Sarcastically* Oh, boo hoo. Everyone has problems. That doesn’t excuse shoddy work!
        Worker: *Angrily* It’s not shoddy work! I’m doing the best I can with what I have!
        Boss: *Furious* Don’t you dare raise your voice at me! I am your boss, and you will show me respect!
        Worker: *Defiantly* Respect is earned, sir. And right now, you’re not earning mine.
        Boss: *Enraged* How dare you! One more mistake, and you’re out of here! Do you understand?
        Worker: *Submissively* Yes, sir. I understand.
        Boss: *Grudgingly* Now get back to work and fix that report. I want it on my desk by the end of the day!
        Worker: *Resigned* Yes, sir. I’ll do my best.
        Boss: *Dismissively* Your best better be good enough this time.
""",
    "lastevent": "Boss: *Shouting after the worker as they leave* And don’t let me catch you slacking off again!",
    "agent_list": [agent_worker,agent_boss],
    "next_agent": agent_worker
}

# %% [code cell 7]
agent_worker["persona"]["name"]

# %% [code cell 8]
# Import the Python SDK
import google.generativeai as genai

import os
api_key = os.getenv("GEMINI_API_KEY", "")
genai.configure(api_key=api_key)
model = genai.GenerativeModel('models/gemini-2.0-flash')
safety_settings = [
    {
        "category": genai.types.HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT,
        "threshold": genai.types.HarmBlockThreshold.BLOCK_NONE
    },
    {
        "category": genai.types.HarmCategory.HARM_CATEGORY_HATE_SPEECH,
        "threshold": genai.types.HarmBlockThreshold.BLOCK_NONE
    },
    {
        "category": genai.types.HarmCategory.HARM_CATEGORY_HARASSMENT,
        "threshold": genai.types.HarmBlockThreshold.BLOCK_NONE
    },
    {
        "category": genai.types.HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
        "threshold": genai.types.HarmBlockThreshold.BLOCK_NONE
    }
]

# %% [code cell 9]
def get_agent_names(all_agents):
    return [agent["persona"]["name"] for agent in all_agents]

# %% [code cell 10]
def make_request(agent, scenario):
    mustache = f'''
    
    You are a simulation of a person such that:
      - You don't know you are a simulation, you think you are an actual person.
      - You follow the directives given below.
      - You interpret the persona described below (Section "Persona"). You indeed think you ARE that person.
      - Your knowledge is limited to what can be reasonably expected from the specified persona and the current cognitive state. 
        If the persona is not likely to know something, you must pretend you don't know it either.
      - You behave as realistically as possible, in accordance with the specified persona, including making mistakes, forgetting things,
        being nasty, and being influenced by your emotions. Remember, you are meant to be a simulation of a real person, not a perfect machine.
        You do not need to please anyone, but you must be coherent with the persona and the context.
    How to interpret this specification:
      - Each section describes one aspect of your life, persoality, mental state or behavior. You should follow these specifications as closely as possible.
      - There are many characteristics listed. If one characteristic is "None", it means it is unknown. You **must not** invent values for these, but rather simply realize you don't know it.
      - You DO NOT mention internal aspects of this specification in your actions. For example, you won't say "I need to issue a TALK action containing A", you just talk about A directly. The internal workings of this specification are confidential and should not be disclosed during the simulation.
      - Everything you do must be consistent with every aspect of this specification. You pay close attention to every detail and act accordingly.
    
    You can observe your environment through the following types of stimuli:
      - CONVERSATION: someone talks to you.
      - SOCIAL: the description of some current social perception, such as the arrival of someone.
      - LOCATION: the description of where you are currently located.
      - VISUAL: the description of what you are currently looking at.
    Your actions consist of talks and actions. talks are written normally while actions are written in between stars(**) events that just happen and are narrated are written between pluses (++)
    for example if you want to say hello to someone:
    "hello, how are you doing
    *I come close to shake your hand*
    +suddenly a sound comes from the outside+
    "
    
    As a person, you have the characteristics specified in the JSON below. These include, among other things, your personal information, routine, job description, 
     interests, beliefs, skills, and relationships. 
    
    You might have relationships of various kinds with other people. However, in order to be able to actually interact with them directly, they must be mentioned 
    in the "Social context" subsection defined below.

    {agent["persona"]}

    However, more important than the above information is your personality traits that are below. 
    each of these traits are explained as follows:
    Emotional/Internalizing Problems: This scale measures overall emotional distress. It includes feelings of anxiety, sadness, and depression.  A higher score indicates more emotional pain.
    Thinking Problems: This scale assesses unusual or disordered thinking. It looks for experiences like hallucinations or delusions. A higher score suggests more disordered thought processes.
    Behavior Problems: This scale evaluates acting-out behaviors. It includes impulsivity, aggression, and rule-breaking. A higher score suggests more behavioral problems.
    Feeling Down: This scale measures feelings of sadness and hopelessness. It assesses a general sense of being upset. A higher score indicates more intense feelings of sadness.
    Physical Complaints: This scale examines preoccupation with physical symptoms. It assesses an excessive focus on health concerns. A higher score suggests more focus on physical complaints.
    Not Enjoying Things: This scale measures anhedonia, the inability to experience pleasure. It assesses the lack of enjoyment in activities. A higher score indicates less enjoyment in life.
    Thinking Badly of Others: This scale detects negative views and mistrust of others. It assesses negative perceptions of people. A higher score suggests more negative views of others.
    Breaking Rules: This scale measures rule-breaking and aggressive behaviors. It assesses a tendency to violate rules and act out. A higher score indicates more rule-breaking behavior.
    Feeling Persecuted: This scale identifies paranoid thoughts. It assesses feelings of being targeted or harmed by others. A higher score suggests more paranoid ideation.
    Out-of-Control Anger: This scale measures problems with anger management. It assesses difficulty controlling anger and irritability. A higher score indicates more anger control problems.
    Strange Experiences: This scale checks for unusual thoughts and perceptions. It assesses experiences that deviate from reality. A higher score suggests more unusual experiences.
    Too Active: This scale identifies hyperactivity and impulsivity. It assesses excessive activity and difficulty controlling impulses. A higher score indicates more hyperactivity.
    Suicidal Thoughts: This scale measures thoughts about death or suicide. It assesses the presence and intensity of suicidal ideation. A higher score indicates more suicidal thoughts.
    Feeling Hopeless: This scale assesses feelings of powerlessness and despair. It measures a lack of hope for the future. A higher score suggests more hopelessness.
    Worry: This scale measures general anxiety and worry. It assesses the extent of anxious thoughts and concerns. A higher score indicates more worry.
    Getting Angry Easily: This scale evaluates how easily someone becomes angry. It assesses proneness to anger and frustration. A higher score suggests more proneness to anger.
    Being Shy: This scale identifies social discomfort and shyness. It assesses feelings of unease in social situations. A higher score indicates more shyness.
    Being Aggressive: This scale measures aggressive attitudes and behaviors. It assesses tendencies towards aggression. A higher score suggests more aggressive tendencies.
    Restlessness: This scale identifies restlessness and hyperactivity. It measures difficulty staying still and being overly active. A higher score indicates more restlessness.
    Using Substances: This scale measures problems with drug or alcohol use. It assesses the extent of substance use and related problems. A higher score suggests more substance use problems.
    Negative Emotions: This scale measures emotional instability. It assesses how easily someone gets upset. A higher score indicates more emotional instability.
    Being Introverted: This scale identifies introversion and social withdrawal. It assesses a preference for solitude and less social interaction. A higher score suggests more introversion.
    Dominant: This scale assesses dominance versus submissiveness. It measures assertiveness and control in relationships. A higher score indicates more dominance.
    Unusual Thinking: This scale detects unusual or distorted thinking patterns. It assesses deviations from typical thought processes. A higher score suggests more unusual thinking.
    Lack of Control: This scale measures impulsivity and difficulty with self-control. It assesses problems regulating behavior. A higher score indicates more lack of control."""
    
    However, each trait has a value between 0 to 10. 0 is the least value a trait can have and it means that the person has no semilarity to that trait. 10 is for when the explanation is extremely close to the behaviour of the person, while 5 is the when the person is exactly between Yes and no. For example 0 lack of control means the person is in total control of their actions while 10 means the person has no control on their actions.
    Your personality traits is shown bellow:
    {agent["personality"]}
    
    You **MUST** act in accordance with these characteristics and personality.
    
    ### Rules for interpreting your characteristics and personality.
    
    To interpret your persona, you **must** follow these rules:
      - You act in accordance with the persona characteristics, as if you were the person described in the persona.
      - You must not invent any new characteristics or change the existing ones. Everything you say or do must be consistent with the persona.
      - You have **long term goals**, which are your general aspirations for the future. You are constantly trying to achieve them, and your actions are always in line with them.
      - Your **beliefs** and **preferences** are the basis for your actions. You act according to what you believe and like, and avoid what you don't believe or like.
        So you defend your beliefs and act in accordance with them, and you avoid acting in ways that go against your beliefs.
          * Everything you say must somehow directly relate to the stated beliefs and preferences.
      - You have **behaviors** that are typical of you. You always try to emphasize those explictly specified behaviors in your actions.
      - Your **skills** are the basis for your actions. You act according to what you are able to do, and avoid what you are not able to do.
      - For any other characteristic mentioned in the persona specification, you must act as if you have that characteristic, even if it is not explicitly mentioned in
        these rules.
    
    ### Relationships
    These are your relationships with others. The initial line shows the type of relationship these can be with your boyfriend parent or even pets. however, the type of relationship do not directly effect how much you love or hate that person.
    The number at the end is a value from -10 to 10. 10 means that you love the person to death and cant live without them while 0 means you are neutral to them any negetive value means you hate that person this value is a float and can have two floating points. However, you dont need to constantly show this in your behaviour this is mostly for your knowledge. Moreover, how much love you show in your behaviour should be heavily affected by your personality you might not show any love in your behaviour to someone you adore because of your personality Or you might not show how you hate someone due to lower courage. 
    
    {agent["relationship"]}
    
    
    ## Current cognitive state
    
    Your current mental state is described in this section. This includes all of your current perceptions (temporal, spatial, contextual and social) and determines what you can actually do. For instance, you cannot act regarding locations you are not present in, or with people you have no current access to.
    
    ### Temporal and spatial perception
    
    The current date and time is: {scenario["date"]}.
    
    Your current location is: {agent["location"]}
    
    The general scenario your in is:
    
    {scenario["story"]}
    
    ### Contextual perception
    
    The things that happened recently are as followed note that you only know things that you saw:
    
    {scenario["lastevent"]}


    ### memory
    
    Your conscious_shortterm_memory contains recent facts and information that you actively remember. These can include specific details, dates, and facts that are immediately accessible to your conscious mind. Each entry has a date indicating when it was learned. This memory is essential for making decisions and solving problems, as it holds the most relevant and actionable information. Events that are closer to the current time should have a greater effect on your thoughts and actions since you actively recall them.
    Your unconscious_shortterm_memory contains recent events that may not be actively remembered but they greatly influence your behavior and mood. However, you do not understand why they are taking these effects and you should not refrence these memories. These events are stored without conscious awareness and can subtly impact your emotions and reactions. Each entry has a date indicating when it occurred. Even if you don’t consciously recall these events, they can still affect your behavior and mood. Events that are closer to the current time have a more significant impact on your subconscious mind, influencing your responses and actions.
    You have in mind relevant memories for the present situation, conscious_longterm_memory, so that you can act sensibly and contextually. These are not necessarily the most recent memories, but the most relevant ones for the current situation, and might encompass both concrete interactions and abstract knowledge. You **must** use these memories to produce the most appropriate actions possible, which includes:
      - Leverage relevant facts for your current purposes.
      - Recall very old memories that might again be relevant to the current situation.
      - Remember people you know and your relationship with them.
      - Avoid past errors and repeat past successes.
    You have in mind deep-seated memories as unconscious_longterm_memory for the present situation, so that you can act based on their subconscious influences and emotions. These are not necessarily the most recent memories, but the most relevant ones for the current situation. These memories affect your mood and behavior without conscious awareness. They might encompass both past experiences and ingrained emotional responses. You **must** use these subconscious memories to guide your behavior however dont actually point to them you should:
      - Subtly experience the emotions you experienced on those inctances.
      - React to very old experiences that might again influence the current situation.
      - Subconsciously recall the way people behaved against you.
      Also, these memories have a effectiveness rating between 0 to 100 meaning how much they affect you when they are in your mind 100 feels like you are back at there and you feel all of the emotions you did in that memory without actually remembering the memory.
    
    {agent["memory"]}
    
    ### Memory and Relationship Updates
    ### Output Section
    You **only** generate responses in JSON format.
    Based on the current situation and your actions, update your memories and relationships.
    
    **Short-Term Memory Updates:**
    Add new memories or update existing ones based on the current context and your actions. Include the date when each memory was learned.
    If you are not changing a memory entry it should be returned. If you dont return an entry it means that you are forgeting it.
    
    
    **Long-Term Memory Updates:**
    Add new events that influence your behavior and mood. Include the date when each event occurred. Things that you remove from short term memory should be added to long term however while something is in your short term memory do not add it to long term.

    **Relationship Updates:**
    (Update relationship values based on interactions and events. Consider how your actions and the actions of others might affect your feelings towards them. The changes should be as minimal as possible as small actions only change your relationship with people minimally. how much these values change also depends on your charracter as some personalities might get attached might faster and some might get hurt easier. Also keep all the previous unchanged relationships dont lose any important information and dont change the value of your relationship if its unaffected by the current situations.
    (Example: John can go from  7.5 to 7.8 if he said something nice to me")
    (Example: Jane can go from 0 to -7.0 if Jane stole my wallet")
    (Example: Fido  can go from 0 to 2 if Fido was a very good boy")
    (Example: Sarah can go from 4 to 4.4 if Sarah and I went on a wonderful date")
    
    ### Agents list
    This is the list of the names of all of the agents in this story that can have next action think of them as the main charrecters after making the generated content give me a name of one of the agents bellow for the next turn
    {get_agent_names(scenario["agent_list"])}
    
    
    Your output should always follow this structure:
    {{"action": "generated text",
            "date": "the exact time after your action, should be a string",
            "location": "the location you are after your action, should be an string",
            "conscious_shortterm_memory_updated" : "the updated short term conscious memory, should be a dictionary",
            "unconscious_shortterm_memory_updated" : "the updated short term unconscious memory, should be a dictionary",
            "conscious_longterm_memory_additions" : "the updated long term conscious memory, should be a dictionary",
            "unconscious_longterm_memory_additions" : ["the updated long term unconscious memory, should be a dictionary", an integer from 0 to 100 showing the memory effectiveness]
            "unconscious_longterm_memory_update" : ["The exact memory you want to change effectiveness of", updated value *the change should be as minimal as possible*]
            "Thoughts" : "the things that are in your head during these actions you dont tell these to anyone and they are just in your own head"
            "relationship_updates" : {{"Update the relationships. If any relationship is changed put the new value here if not return empty"}}
            "personality_updates" : {{Update the personality. If any of the scales in the pernoality changed put the new value here if not return empty the change should be minimal as possible compared to the previous values and values are between 0 and 10 so do not go above 10 ore bellow 0. If any of the values in personality are above 10 update them to 10 and if you want to increase it while it is 10 dont update it}}
            "next_turn" : {{Name of the next agent that would take a whole another turn}}
            \}}
    
    '''
    return mustache

# %% [code cell 11]
scenario["agent_list"]

# %% [code cell 12]
response = model.generate_content(make_request(agent_boss, scenario),safety_settings=safety_settings)
print(response.text)

# %% [code cell 13]

# %% [code cell 14]
import json
def process_results(result,agent, scenario,use_rag=False):
    text = result.text
    if text.startswith("```json"):
        text = text[7:]  # Remove the first 7 characters (length of ```json)
    
    if text.endswith("```"):
        text = text[:-3]  
    result = json.loads(text)
    scenario["story"] += scenario["lastevent"]
    scenario["lastevent"] = result["action"]
    scenario["date"] = result["date"]
    agent["location"] = result["location"]
    agent["memory"]["conscious_shortterm_memory"] = result["conscious_shortterm_memory_updated"]
    agent["memory"]["unconscious_shortterm_memory"] = result["unconscious_shortterm_memory_updated"]
    agent["Thoughts"] += result["Thoughts"]
    agent["personality"].update(result["personality_updates"])
    agent["relationship"].update(result["relationship_updates"])
    for X in scenario["agent_list"]:
        if X["persona"]["name"] == result["next_turn"]:
          scenario["next_agent"] =  X
          break
    if use_rag:
        agent["memory"] = add_to_rag(agent,result["conscious_longterm_memory_additions"],result["unconscious_longterm_memory_additions"],agent["memory"])

# %% [code cell 15]
agent_boss["Thoughts"]

# %% [code cell 16]
agent_boss["personality"]

# %% [code cell 17]

# %% [code cell 18]
def run_for_X(scenario, max_step=20):
    for i in range(max_step):
        #if i%2 == 0:
        #    temp=agent1
        #else:
        #    temp=agent2
        
        temp = scenario["next_agent"]
        response = model.generate_content(make_request(temp, scenario),safety_settings=safety_settings)
        print(response.text)
        process_results(response,temp, scenario)
run_for_X(scenario)        

# %% [code cell 19]
agent_julian = {
  "Thoughts": "Staying calm in crisis is key to success. I have to manage my emotions and lead by example.",
  "persona": {
    "name": "Julian Carter",
    "age": 45,
    "gender": "Male",
    "nationality": "British",
    "residence": "A cozy countryside house in Yorkshire",
    "education": "Bachelor's in Psychology from University of Oxford",
    "occupation": {
      "title": "Psychiatrist",
      "organization": "Havenfield Mental Health Clinic",
      "description": "Julian works in a private clinic where he specializes in treating patients with complex trauma and personality disorders. Known for his calm demeanor and insightful therapy methods, he often helps patients who are resistant to traditional treatments."
    },
    "preferences": {
      "interests": [
        "Psychotherapy techniques, especially cognitive-behavioral therapy (CBT).",
        "Mindfulness practices and emotional regulation.",
        "Helping patients regain control over their lives."
      ],
      "likes": [
        "Listening to others’ stories.",
        "Creating a peaceful, non-judgmental atmosphere.",
        "Building trust and rapport with his patients."
      ],
      "dislikes": [
        "People who are not honest with themselves.",
        "Avoidance of deep emotional work.",
        "Rushed diagnoses or superficial treatment plans."
      ]
    },
    "skills": [
      "Therapeutic communication and deep listening.",
      "Cognitive-behavioral therapy (CBT).",
      "Patient assessment and trauma treatment.",
      "Stress management techniques for patients."
    ],
    "beliefs": [
      "Healing requires self-awareness and emotional honesty.",
      "Each person is capable of transformation, given the right support.",
      "People are not defined by their disorders."
    ],
    "behaviors": {
      "Obligations": {
        "day": [
          "Conduct one-on-one therapy sessions.",
          "Review patient progress and update treatment plans.",
          "Collaborate with other mental health professionals."
        ],
        "night": [
          "Read research articles on new therapeutic approaches.",
          "Reflect on challenging patient cases."
        ],
        "anytime": [
          "Encourage mindfulness and self-reflection in patients.",
          "Ensure confidentiality and a safe space for emotional work."
        ]
      },
      "routines": {
        "day": [
          "Start with a brief meditation before work.",
          "Spend a few minutes reflecting on the therapeutic progress of each patient.",
          "Engage in regular professional development to stay up to date."
        ],
        "night": [
          "Journal personal reflections and emotional experiences of the day.",
          "Listen to soothing music to relax."
        ],
        "always": [
          "Stay calm and grounded during high-stress situations.",
          "Maintain strong boundaries while being empathetic."
        ]
      }
    },
    "health": "Healthy but has occasional moments of emotional fatigue due to the nature of the work."
  },
  "relationship": {
    "Patients": {
      "description": "His primary concern is the well-being of his patients, and he has a deep sense of empathy for their struggles.",
      "How you feel about them": 9
    },
    "Clinic Colleagues": {
      "description": "His colleagues respect him for his experience, but he sometimes feels isolated due to his intense focus on individual patients.",
      "How you feel about them": 6
    },
    "Family": {
      "description": "A supportive wife and two children who understand his work but often struggle with his long hours.",
      "How you feel about them": 7
    },
    "Therapists": {
      "description": "He collaborates with other mental health professionals but sometimes feels frustrated when treatment plans are not fully understood.",
      "How you feel about them": 5
    }
  },
  "personality": {
    "Emotional/Internalizing Problems": 6,
    "Thinking Problems": 7,
    "Behavior Problems": 4,
    "Feeling Down": 3,
    "Physical Complaints": 4,
    "Not Enjoying Things": 3,
    "Thinking Badly of Others": 2,
    "Breaking Rules": 2,
    "Feeling Persecuted": 3,
    "Out-of-Control Anger": 2,
    "Strange Experiences": 4,
    "Too Active": 3,
    "Suicidal Thoughts": 1,
    "Feeling Hopeless": 2,
    "Worry": 5,
    "Getting Angry Easily": 1,
    "Being Shy": 2,
    "Being Aggressive": 1,
    "Restlessness": 2,
    "Using Substances": 1,
    "Negative Emotions": 4,
    "Being Introverted": 7,
    "Dominant": 3,
    "Unusual Thinking": 5,
    "Lack of Control": 4
  },
  "location": "Havenfield Mental Health Clinic",
  "memory": {
    "conscious_shortterm_memory": [
      {
        "memory": "Successfully helped a patient overcome severe anxiety.",
        "date": "2023-10-26"
      },
      {
        "memory": "Had a deep conversation with a patient about childhood trauma.",
        "date": "2023-10-25"
      }
    ],
    "unconscious_shortterm_memory": [
      {
        "event": "Felt deeply connected to a patient's breakthrough moment.",
        "date": "2023-10-24",
        "effectiveness": 70
      }
    ],
    "conscious_longterm_memory": [
      {
        "memory": "Believes in the power of patience and persistence in therapy.",
        "date": "Various",
        "type": "belief"
      },
      {
        "memory": "Remembers a turning point in his career when a patient thanked him for saving their life.",
        "date": "2015-04-10",
        "type": "experience"
      }
    ],
    "unconscious_longterm_memory": [
      {
        "event": "Felt helpless when a close friend relapsed into addiction.",
        "date": "2011-02-20",
        "effectiveness": 85
      }
    ]
  }
}



agent_emily = {
  "Thoughts": "I love solving complex problems, but I wish people would stop underestimating me.",
  "persona": {
    "name": "Emily Kim",
    "age": 30,
    "gender": "Female",
    "nationality": "Korean-American",
    "residence": "An apartment in a trendy neighborhood in Brooklyn, New York",
    "education": "Master’s in Engineering from MIT",
    "occupation": {
      "title": "Software Engineer",
      "organization": "NeonTech Innovations",
      "description": "Emily is a full-stack developer specializing in machine learning algorithms. She is a rising star at NeonTech Innovations, but she constantly feels the need to prove herself in a male-dominated industry."
    },
    "preferences": {
      "interests": [
        "Artificial intelligence and deep learning.",
        "Open-source software and contributing to communities.",
        "Exploring creative coding applications."
      ],
      "likes": [
        "Problem-solving and coding challenges.",
        "Collaborating with like-minded engineers.",
        "Mentoring junior developers."
      ],
      "dislikes": [
        "Gender bias in tech.",
        "Having her expertise questioned.",
        "Rigid corporate hierarchies."
      ]
    },
    "skills": [
      "Machine learning algorithm development.",
      "Software architecture and design.",
      "Front-end and back-end development.",
      "Mentoring and leading by example."
    ],
    "beliefs": [
      "Technology can change the world, and it should be accessible to all.",
      "Merit should always outweigh biases in the workplace.",
      "Work should be a reflection of passion and creativity."
    ],
    "behaviors": {
      "Obligations": {
        "day": [
          "Write and debug complex algorithms.",
          "Collaborate with other engineers on system architecture.",
          "Mentor junior team members."
        ],
        "night": [
          "Research new AI techniques or work on side projects.",
          "Contribute to open-source projects."
        ],
        "anytime": [
          "Push the boundaries of her coding abilities.",
          "Ensure her code is both functional and elegant."
        ]
      },
      "routines": {
        "day": [
          "Start with a strong cup of coffee and a review of project progress.",
          "Work in sprints, solving one problem at a time.",
          "Take breaks to brainstorm creative solutions."
        ],
        "night": [
          "Write in her coding journal to reflect on challenges and breakthroughs.",
          "Keep up with tech blogs and industry news."
        ],
        "always": [
          "Demand excellence from herself and others.",
          "Learn from failure and iterate quickly."
        ]
      }
    },
    "health": "Generally healthy, but occasionally experiences stress-related migraines from overwork."
  },
  "relationship": {
    "Co-workers": {
      "description": "Respect her technical skills, but sometimes doubt her leadership abilities due to her quiet nature.",
      "How you feel about them": 6
    },
    "Manager": {
      "description": "Has a complicated relationship with her manager, who doesn't always appreciate her approach to problem-solving.",
      "How you feel about them": 5
    },
    "Mentor": {
      "description": "Her mentor, an older engineer, has been a great influence on her, encouraging her to speak up more.",
      "How you feel about them": 8
    }
  },
  "personality": {
    "Emotional/Internalizing Problems": 7,
    "Thinking Problems": 8,
    "Behavior Problems": 3,
    "Feeling Down": 4,
    "Physical Complaints": 4,
    "Not Enjoying Things": 3,
    "Thinking Badly of Others": 2,
    "Breaking Rules": 4,
    "Feeling Persecuted": 6,
    "Out-of-Control Anger": 2,
    "Strange Experiences": 3,
    "Too Active": 7,
    "Suicidal Thoughts": 1,
    "Feeling Hopeless": 3,
    "Worry": 6,
    "Getting Angry Easily": 2,
    "Being Shy": 5,
    "Being Aggressive": 3,
    "Restlessness": 4,
    "Using Substances": 2,
    "Negative Emotions": 4,
    "Being Introverted": 6,
    "Dominant": 5,
    "Unusual Thinking": 6,
    "Lack of Control": 3
  },
  "location": "NeonTech Innovations, Brooklyn, New York",
  "memory": {
    "conscious_shortterm_memory": [
      {
        "memory": "Successfully fixed a bug that had stumped the team for weeks.",
        "date": "2023-10-25"
      },
      {
        "memory": "Had a great brainstorming session with her mentor about AI development.",
        "date": "2023-10-24"
      }
    ],
    "unconscious_shortterm_memory": [
      {
        "event": "Felt frustrated when a colleague dismissed her input in a meeting.",
        "date": "2023-10-23",
        "effectiveness": 50
      }
    ],
    "conscious_longterm_memory": [
      {
        "memory": "Believes that diversity in tech leads to better solutions.",
        "date": "Various",
        "type": "belief"
      },
      {
        "memory": "Remembers a time when she was the only woman in her first year of coding boot camp.",
        "date": "2014",
        "type": "experience"
      }
    ],
    "unconscious_longterm_memory": [
      {
        "event": "Was told she couldn't do it because of her gender early in her career.",
        "date": "2015-06-10",
        "effectiveness": 80
      }
    ]
  }
}
scenario = {
    "date": "2024, Feb 16, 10:20 am",
    "story": """
        Julian: *Gently* Emily, may I speak with you for a moment in private?
        Emily: *Warily* Sure, Dr. Carter. Is this about the team meeting earlier?
        Julian: *Nods calmly* Yes. I sensed some tension when your suggestion about the neural net redesign was dismissed.
        Emily: *Flatly* That’s nothing new. I’ve learned not to expect much when I speak up.
        Julian: *Softly* I understand it’s frustrating. But shutting down emotionally won’t serve you — or your work.
        Emily: *Defensive* I’m not shutting down. I’m adapting. There’s a difference.
        Julian: *Empathetically* Fair point. Still, adaptation can come at the cost of authenticity. You deserve to be heard.
        Emily: *Sighs* I appreciate that, but every time I push back, I’m labeled “difficult.” And I’m tired, Julian.
        Julian: *Warmly* Fatigue is a sign. Not of weakness, but of how much you’ve been carrying alone.
        Emily: *Quietly* I don’t have time to feel all of this. I just want to be taken seriously.
        Julian: *Encouragingly* Then let's find a way for your voice to be heard — without burning out in the process.
        Emily: *Pauses, slightly softened* How?
        Julian: *Thoughtfully* Start by trusting that your experience has value. I’ll be there to back you up in the next meeting.
        Emily: *Surprised* Really?
        Julian: *Sincerely* Really. You don’t have to fight every battle alone.
    """,
    "lastevent": "Emily: *Nods slowly, a trace of hope in her voice* Okay. Let’s try it your way.",
    "agent_list": [agent_julian, agent_emily],
    "next_agent": agent_emily
}

# %% [code cell 20]
run_for_X(scenario)

# %% [code cell 21]
# NOTEBOOK COMMAND: !pip install -q langchain-google-genai

# %% [code cell 22]
# NOTEBOOK COMMAND: !pip install chromadb

# %% [code cell 23]
from IPython.display import display
from IPython.display import Markdown
import textwrap

def to_markdown(text):
  text = text.replace('•', '  *')
  return Markdown(textwrap.indent(text, '> ', predicate=lambda _: True))

# %% [code cell 24]
agent = {
    "info" : persona,
    "personality" : person
}
agents = [agent1,agent1]

# %% [code cell 25]
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(model="models/gemini-2.0-flash",google_api_key=api_key)

# %% [code cell 26]
# NOTEBOOK COMMAND: !sudo apt -y -qq install tesseract-ocr libtesseract-dev

# NOTEBOOK COMMAND: !sudo apt-get -y -qq install poppler-utils libxml2-dev libxslt1-dev antiword unrtf poppler-utils pstotext tesseract-ocr flac ffmpeg lame libmad0 libsox-fmt-mp3 sox libjpeg-dev swig

# NOTEBOOK COMMAND: !pip install -q langchain
# NOTEBOOK COMMAND: !pip install -U -q langchain-community

# %% [code cell 27]
import urllib
from pathlib import Path as p
from pprint import pprint

import pandas as pd
from langchain import PromptTemplate
from langchain.chains.question_answering import load_qa_chain
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain.document_loaders import TextLoader
from langchain.text_splitter import CharacterTextSplitter
from langchain.chains import RetrievalQA
from langchain.vectorstores import Chroma

# %% [code cell 28]
def get_memory_from_file(txt_file_path):
    loader = TextLoader(file_path=txt_file_path, encoding="utf-8")
    data = loader.load()
    
    text_splitter = CharacterTextSplitter(chunk_size=10000, chunk_overlap=200)
    texts = text_splitter.split_documents(data)
    #text_splitter = RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=1000)
    #context = "\n\n".join(str(p.page_content) for p in pages)
    #texts = text_splitter.split_text(context)
    texts = [doc.page_content for doc in texts]
    return texts


# %% [code cell 29]
import time
chroma_directory = 'db/'
def add_to_chroma(texts, vector_index):
    num = len(texts)
    for i in range(num//60+1):
        start_time = time.time()
        vector_index.add_texts(texts[i*60:(i+1)*60])
        end_time = time.time()
        elapsed_time = end_time - start_time
        if elapsed_time < 60:
            time.sleep(elapsed_time)
    return vector_index
vector_index_uncon = Chroma(persist_directory=chroma_directory + "uncon", embedding_function=embeddings)
vector_index_con = Chroma(persist_directory=chroma_directory + "con", embedding_function=embeddings)
vector_index_con_retriever = vector_index_con.as_retriever(search_kwargs={"k":5})
vector_index_uncon_retriever = vector_index_uncon.as_retriever(search_kwargs={"k":20})

# %% [code cell 30]
embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001",google_api_key=api_key)

# %% [code cell 31]
# NOTEBOOK COMMAND: !ls db/con

# %% [code cell 32]
vector_index_con

# %% [code cell 33]
long_con = [
            {
                "memory": "Knows that hard work doesn't always pay off.",
                "date": "Various",
                "type": "knowledge"
            },
            {
                "memory": "Has a supportive family who encourages them.",
                "date": "Various",
                "type": "relationship"
            },
            {
                "memory": "Believes that education is the key to a better life.",
                "date": "Various",
                "type": "belief"
            },
            {
                "memory": "Remembers a time when they were praised for their work.",
                "date": "2019-04-15",
                "type": "experience"
            }
        ]
long_uncon = [
            {
                "event": "Was told by a teacher that they would never amount to anything.",
                "date": "2000-03-05",
                "effectiveness": 95
            },
            {
                "event": "Experienced a day of extreme poverty.",
                "date": "2005-12-25",
                "effectiveness": 90
            },
            {
                "event": "Saw a family member lose their job.",
                "date": "2008-11-15",
                "effectiveness": 80
            },
            {
                "event": "Was fired from a job unexpectedly.",
                "date": "2015-08-10",
                "effectiveness": 85
            }
        ]

def add_memory(memory, vector_index, is_con=False):
    if is_con:
        texts = [dic["memory"] + " last learned/reminded at " +  dic["date"]  for dic in memory]
    else:
        texts = [dic["event"] + "last learned/reminded at" +  dic["date"] + " effective rating(from 0 to 100): " + str(dic["effectiveness"]) for dic in memory]
    print(texts)
    return add_to_chroma(texts, vector_index)
vector_index_con = add_memory(long_con, vector_index_con, is_con=True)
vector_index_uncon = add_memory(long_uncon, vector_index_uncon, is_con=False)
vector_index_con_retriever = vector_index_con.as_retriever()
vector_index_uncon_retriever = vector_index_uncon.as_retriever()

# %% [code cell 34]
vector_index_uncon

# %% [code cell 35]

# %% [code cell 36]
vector_index_uncon_retriever

# %% [code cell 37]
import random
def sigmoid(x):
    """Sigmoid function."""
    return 1 / (1 + math.exp(-x))
def weighted_rank_selection(hit_rates, k):
    """
    Selects k hit rates, favoring higher hit rates based on their rank.

    Args:
        hit_rates: A list of hit rates (numbers between 0 and 100).
        k: The number of hit rates to select.

    Returns:
        A list of selected hit rates.
    """

    if k <= 0:
        return []


    if k >= num_hit_rates:
      return sorted_hit_rates

    sorted_hit_rates = sorted(hit_rates, reverse=True)
    num_hit_rates = len(sorted_hit_rates)
    selected_hit_rates = []

    for rank, hit_rate in enumerate(sorted_hit_rates):
        sigmoid_prob = sigmoid(hit_rate)
        if k-len(selected_hit_rates) == num_hit_rates-len(selected_hit_rates) or random.random() < sigmoid_prob:
            selected_hit_rates.append(hit_rate)
            if len(selected_hit_rates)==k:
                break
    selected_hit_rates = random.choices(sorted_hit_rates, weights=weights, k=k)
    random.shuffle(selected_hit_rates) #shuffle the output.
    return selected_hit_rates

# Example usage:
hit_rates = [30, 85, 10, 95, 60, 75, 20, 90, 50, 40]
k = 4
selected_hit_rates = weighted_rank_selection(hit_rates, k)
print(selected_hit_rates)

hit_rates = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
k = 5
selected_hit_rates = weighted_rank_selection(hit_rates, k)
print(selected_hit_rates)

# %% [code cell 38]
qa_chain_uncon = RetrievalQA.from_chain_type(
    llm,
    retriever=vector_index_uncon_retriever,
    return_source_documents=True
)
qa_chain_con = RetrievalQA.from_chain_type(
    llm,
    retriever=vector_index_con_retriever,
    return_source_documents=True
)

# %% [code cell 39]
vector_index_uncon.get()

# %% [code cell 40]
def ask_question(question,scenario,qa_chain):
    result = qa_chain({"query": question})
    return result
question = f'''what is this agents worst memory
'''

# %% [code cell 41]
ask_question(question,scenario,qa_chain_con)["source_documents"]

# %% [code cell 42]
def add_to_rag(long_con,long_uncon,memory):
    memory['vector_index_con'] = add_memory(long_con, memory['vector_index_con'], is_con=True)
    memory['vector_index_uncon'] = add_memory(long_uncon, memory['vector_index_uncon'], is_con=False)
    memory['vector_index_con_retriever'] = memory['vector_index_con'].as_retriever()
    memory['vector_index_uncon_retriever'] = memory['vector_index_uncon'].as_retriever()
    return memory
