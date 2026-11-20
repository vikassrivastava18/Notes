## Neo4j

### Create a node
```
from langchain_neo4j.graphs.graph_document import Node

# Create a Book node with a unique identifier
book = Node(
    id="building-knowledge-graphs",
    type="Book",
    properties={"title": "Building Knowledge Graphs"}
)

print(book.id, book.type, book.properties['title'])
visualize_node(book)
```

### Create a relationship
```
from langchain_neo4j.graphs.graph_document import Relationship

relationships = []

for author in [jesus, jim]:
  	# Create a Relationship between book and each author
    relationships.append(Relationship(
    	source=book, 
      	target=author, 
      	type="WRITTEN_BY"
    ))

visualize_graph([book, jesus, jim], relationships)
```

### Save node and relationships

```
# Connect to the Neo4j Database
graph = Neo4jGraph(url=NEO4J_URL, username=NEO4J_USERNAME, password=NEO4J_PASSWORD)

# Define the collection of graph documents
graph_document = GraphDocument(
    nodes=[book, jesus, jim], 
    relationships=[written_by_jesus, written_by_jim]
)

# Save the data to your graph
graph.add_graph_documents([graph_document])

graph.refresh_schema()
print(graph.schema)
```

### Match
```
MATCH(p:Person)-[a:ACTED_IN]->(m:Movie)
WHERE a.name = 'Tom Hanks'
RETURN a.name, m.title AS movieTitle, r.roles AS roles
```

### Creating patterns
```
CREATE (p:Person {name: "Adam"})
CREATE (c: Company {name: "Neo4j"})
CREATE (p)-[:WORKS_FOR]->(c)

MERGE (p:Person {name: "Adam"})
MERGE (c: Company {name: "Neo4j"})
```

### Query
```
graph.query(
	"Match (p:Person {name: $name}) RETURN p",
	{"name": "Your name"}
)
```


### Building a text-to-Cypher chain
prompt = SystemMessagePromptTemplate.from_template(
"""
You are an expert Neo4j developer. Use the following database schema to write a Cypher statement to answer the user's question....

Schema: {schema}
Question: {question}
""", partial_variables={"schema": graph.schema}
)

`Compile the chain`
 ```
cypher_chain = cypher_prompt | llm | StrOutputParser()
```

`Invoke the chain`
```
cypher_chain.invoke({"question": "Who wrote buildinjg knowledgen graphs?"})

QA_PROMPT = "You are a helpful assistant. Use the data retrieved from the graph to answer the user's question. Data: {context}"

answer_prompt = ChatPromptTemplate.from_messages([
	SystemMessagePromptTemplate.from_template(QA_PROMPT),
	HumanMessagePromptTemplate.from_template("Question: {question}")

])
```

`Invoke the graph`
```
qa_prompt = ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template(QA_PROMPT),
    HumanMessagePromptTemplate.from_template("Question: {question}")
])

qa_chain = {
  	# Use output of text_to_cypher to get database results
    "context": text_to_cypher_chain | RunnableLambda(lambda cypher: graph.query(cypher)),
    # Pass the user input through to the "question" variable
    "question": RunnablePassthrough()
} | qa_prompt | llm | StrOutputParser()

res = qa_chain.invoke({"question": "What companies is Harrison Chase connected to?"})
print(res)
```

