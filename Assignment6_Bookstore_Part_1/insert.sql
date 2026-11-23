PRAGMA foreign_keys = ON;

INSERT INTO category (categoryId, categoryName, categoryImage) VALUES
(1, 'Graphic Design and Typography', 'graphic-design.jpg'),
(2, 'Interaction and Speculative Design', 'interaction-design.jpg'),
(3, 'Art History and Visual Culture', 'art-history.jpg'),
(4, 'Architecture and Spatial Design', 'architecture.jpg');

INSERT INTO book (bookId, categoryId, title, author, isbn, price, image, readNow) VALUES
(1, 1, 'Thinking with Type', 'Ellen Lupton', '9781568989693', 24.95, 'thinking-with-type.jpg', 1),
(2, 1, 'Graphic Design: The New Basics', 'Ellen Lupton and Jennifer Cole Phillips', '9781616893323', 35.00, 'graphic-design-new-basics.jpg', 1),
(3, 1, 'Grid Systems in Graphic Design', 'Josef Müller-Brockmann', '9783721201451', 49.95, 'grid-systems.jpg', 0),
(4, 2, 'The Design of Everyday Things', 'Don Norman', '9780465050659', 21.99, 'design-everyday-things.jpg', 1),
(5, 2, 'Don''t Make Me Think, Revisited', 'Steve Krug', '9780321965516', 32.99, 'dont-make-me-think.jpg', 1),
(6, 2, 'Speculative Everything: Design, Fiction, and Social Dreaming', 'Anthony Dunne and Fiona Raby', '9780262019842', 39.95, 'speculative-everything.jpg', 0),
(7, 3, 'Ways of Seeing', 'John Berger', '9780140135152', 17.00, 'ways-of-seeing.jpg', 1),
(8, 3, 'Interaction of Color', 'Josef Albers', '9780300179354', 25.00, 'interaction-of-color.jpg', 1),
(9, 3, 'The Story of Art', 'E. H. Gombrich', '9780714832470', 34.95, 'story-of-art.jpg', 0),
(10, 4, 'A Pattern Language: Towns, Buildings, Construction', 'Christopher Alexander et al.', '9780195019193', 59.95, 'pattern-language.jpg', 0),
(11, 4, '101 Things I Learned in Architecture School', 'Matthew Frederick', '9780262062664', 18.95, '101-things-architecture.jpg', 1),
(12, 4, 'The Eyes of the Skin: Architecture and the Senses', 'Juhani Pallasmaa', '9781119941286', 26.95, 'eyes-of-the-skin.jpg', 0);


