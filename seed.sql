BEGIN;
INSERT INTO users(username,password,role,name,email,bio) VALUES ('student01','Student123','student','Alex Tan','alex@example.invalid','Year 3 student'),('student02','Student456','student','Maya Lim','maya@example.invalid','Year 3 student'),('lecturer01','Lecturer123','lecturer','Dr. Robin Lee','robin@example.invalid','Computing lecturer'),('lecturer02','Lecturer456','lecturer','Dr. Casey Wong','casey@example.invalid','Computing lecturer'),('admin01','Admin123','admin','Jordan Noor','jordan@example.invalid','Portal administrator');
INSERT INTO modules(code,title,lecturer_id) VALUES ('CSS301','Computer Systems Security',3),('DBS301','Database Systems',4);
INSERT INTO enrollments VALUES (1,1),(1,2),(2,1),(2,2);
INSERT INTO results VALUES (1,1,82),(1,2,74),(2,1,69),(2,2,91);
INSERT INTO attendance VALUES (1,1,'2026-11-23','Present'),(1,2,'2026-11-24','Late'),(2,1,'2026-11-23','Absent'),(2,2,'2026-11-24','Present');
INSERT INTO tickets(owner_id,subject,message) VALUES (1,'Module enrollment','Please confirm my enrollment.'),(2,'Attendance review','Please review my attendance.');
INSERT INTO documents(owner_id,filename,content) VALUES (1,'sample-alex.txt',convert_to('Fictional academic document for Alex.','UTF8')),(2,'sample-maya.txt',convert_to('Fictional academic document for Maya.','UTF8'));
COMMIT;
