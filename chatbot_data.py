# Dictionary of responses
responses = {
    'hod': 'Dr. Malini M Patil is the Head of Department for Computer Science and Engineering.',
    'principal': 'Dr. Nagashettappa Biradar is the Principal of RVITM.',
    'college fees': 'The fees structure at RVITM is as follows: \n - Management Quota: Rs. 30 lakhs for 4 years \n - KCET Quota: Rs. 1.25 lakhs per year.',
    'hello': 'Hello! How can I help you today?',
    'hi': 'Hi! How can I assist you?',
    'bye': 'Goodbye! Have a great day!',
    'address': 'RVITM is located at: [College address]',
    'hostel': 'Yes, we provide hostel facilities for both boys and girls.',
    'timing': 'College timing is from 9:00 AM to 4:30 PM, Monday to Friday.',
    'courses': 'We offer various engineering courses including Computer Science, Electronics, Mechanical, and more.',
    'faculties': 'Dr. Malini M Patil	(Professor and Head)\n Dr.Anitha J	(Professor)\n Mrs Shridevi Desai\n Mr. Sudheendra B S	(Professor of Practicel)\n Dr.Deepak N A	(Associate Professor)\n Dr. Savitha G	(Associate Professor)\n Dr. Mallanagouda Patil	(Associate Professor)\n Dr. Surbhi Agrawal	(Associate Professor)\nDr. Anil Kumar B	(Assistant Professor)\n Dr. Nandita Bangera	(Assistant Professor)\n Dr. Roopashree S	(Assistant Professor)\n Dr. Syeda Ayesha Unisa	(Assistant Professor)\n Dr. Shashidhar Virupaksha	(Assistant Professor)\n Mrs. Rachana M S	(Assistant Professor)\n Mrs. Srividhya V R	(Assistant Professor)\n Mrs. Padmasree.N	(Assistant Professor)\n Mrs. Prabhavathi K	(Assistant Professor)\n Mrs. Uppin Rashmi	(Assistant Professor)\n Mrs.Bhavya N Javagal	(Assistant Professor)\n Mrs.Shridevi A Desai 	(Assistant Professor)\n Mr. Ravichandran G	(System Administrator)\n Mr. Santhosh Kumar K P	(Programmer)\n Mrs. Pallavi Kulkarni	(Programmer)\n K.Ramakrishna Shetty	(Programmer)\n Mrs. Priya Prabhu	(Instructor)\n Mrs. Nandini TK	(Instructor)\n Ms. Geetha R	(Office Executive)',
    'admission': 'For admission inquiries, please visit our college website or contact the admission office.',
    'system': 'The system is designed to help students with their academic and administrative needs. It provides information about courses, faculty, events, and more. The system is user-friendly and easy to navigate.',
    'thanks': 'You\'re welcome!',
    'Office Executive':'Ms. Geetha R	(Office Executive)',
    'thank you': 'You\'re welcome!',
    'rvitm': 'Rashtreeya Vidhyalaya Institute of Technology and Management',
    'what does the cse department specialize in': 'The CSE department focuses on computer science principles, software and hardware technologies, programming, and system design.',
    'who can i contact for admissions-related queries': 'For admissions, please contact the admissions office at [email/phone number].',
    'what are the facilities available in the cse department': 'Our department offers state-of-the-art labs, high-speed internet, a departmental library, and collaborative project spaces.',
    'what undergraduate programs are offered in the cse department': 'We offer a Bachelor of Engineering (BE) in Computer Science and Engineering.',
    'are there any postgraduate programs in the department': 'Yes, we offer an M.Tech in Computer Science and Engineering and specializations in AI, Data Science, etc.',
    'what is the credit structure for the program': 'The program consists of core courses, electives, and project work, with a total of 160 credits for undergraduate programs.',
    'what are the placement statistics for the cse department': 'Our placement statistics are consistently above 90%, with top recruiters like Google, Microsoft, Infosys, and TCS.',
    'are internships mandatory': 'Yes, internships are mandatory for all students in their final year. The department facilitates internship opportunities with leading companies.',
    ''
    'default': 'I apologize, but I don\'t have information about that. Please try asking something else or contact the college directly.'
}


def get_response(user_input):
    # Convert user input to lowercase for better matching
    user_input = user_input.lower().strip()
    
    # Check for keywords in user input
    for key in responses:
        if key in user_input:
            return responses[key]
    
    # If no matching response is found, return default response
    return responses['default']


