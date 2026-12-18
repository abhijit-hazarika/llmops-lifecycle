\# End-to-End LLMOps Lifecycle



!\[Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)

!\[FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge\&logo=fastapi\&logoColor=white)

!\[Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge\&logo=docker\&logoColor=white)

!\[Gradio](https://img.shields.io/badge/Gradio-F97316?style=for-the-badge)

!\[HuggingFace](https://img.shields.io/badge/Hugging\_Face-FFD21E?style=for-the-badge\&logo=huggingface\&logoColor=black)



\## Project Overview



An end-to-end LLMOps implementation demonstrating the

deployment, serving, monitoring and performance

benchmarking of a Large Language Model.



The project explores practical AI engineering through

containerised deployment, REST API integration,

interactive user interfaces and concurrent load testing.



\## Project Objectives



\- Deploy an LLM within a containerised environment.

\- Expose model inference through REST APIs.

\- Provide an interactive Gradio user interface.

\- Implement application monitoring.

\- Evaluate latency, throughput and concurrent performance.

\- Demonstrate reproducible AI application deployment.



\## Technology Stack



| Component | Technology |

|---|---|

| Programming Language | Python |

| API Framework | FastAPI |

| User Interface | Gradio |

| Model Ecosystem | Hugging Face |

| Containerisation | Docker |

| Monitoring | Application Monitoring / W\&B Integration |

| Performance Testing | Python |

| Version Control | Git and GitHub |



\## High-Level Architecture



```mermaid

flowchart TD

&#x20;   A\[End User] --> B\[Gradio UI]

&#x20;   C\[API Consumer] --> D\[FastAPI Service]

&#x20;   B --> D

&#x20;   D --> E\[LLM Inference Engine]

&#x20;   E --> F\[Hugging Face Model]

&#x20;   D --> G\[Application Monitoring]

&#x20;   H\[Load Testing Client] --> D



&#x20;   subgraph Docker Container

&#x20;       B

&#x20;       D

&#x20;       E

&#x20;       F

&#x20;       G

&#x20;   end

```



\## Repository Structure



```text

llmops-lifecycle/

├── main.py

├── model.py

├── monitoring.py

├── ui.py

├── start.py

├── load\_test.py

├── Dockerfile

├── requirements.txt

├── .env.example

├── .gitignore

├── .dockerignore

└── README.md

```



\## Deployment



\### Prerequisites



\- Docker Desktop

\- Git

\- Sufficient memory and storage for model execution



\### Build Docker Image



```bash

docker build -t llmops-lifecycle:1.0 .

```



\### Run Application



Configure a local .env file using .env.example,

with appropriate environment values.



```bash

docker run -d --name llmops-app --env-file .env -p 127.0.0.1:8000:8000 -p 127.0.0.1:7860:7860 -v llmops-model-cache:/app/hf\_cache llmops-lifecycle:1.0

```



\### Access Application



| Service | Address |

|---|---|

| FastAPI | http://localhost:8000 |

| API Documentation | http://localhost:8000/docs |

| Gradio Interface | http://localhost:7860 |



\## Performance Benchmarking



\### Concurrent Load Test



The application was evaluated using five concurrent

users and a total of fifteen requests.



| Metric | Observed Result |

|---|---:|

| Concurrent Users | 5 |

| Total Requests | 15 |

| Successful Requests | 15 |

| Success Rate | 100% |

| Average Request Latency | 36.19 seconds |

| Minimum Latency | 7.00 seconds |

| Maximum Latency | 44.94 seconds |

| Average Inference Time | 8.42 seconds |

| Total Tokens Generated | 2,625 |

| Test Duration | 126.26 seconds |

| Throughput | 0.119 requests/sec |



\### Key Observations



\- All requests completed successfully during the test.

\- Request latency increased under concurrent load.

\- Inference optimisation and request scheduling require

&#x20; further evaluation.

\- Containerisation provides a reproducible deployment

&#x20; environment.



These results represent a local experimental deployment

and are not production-scale performance guarantees.



\## Engineering Concepts Demonstrated



\- Large Language Model deployment

\- LLM inference serving

\- REST API integration

\- Containerised application architecture

\- AI application monitoring

\- Model caching

\- Concurrent request handling

\- Performance benchmarking

\- Environment-based configuration



\## Future Enhancements



\- GPU-accelerated inference

\- Dynamic request batching

\- Model quantisation

\- Kubernetes deployment

\- Automated CI/CD pipelines

\- Advanced LLM observability

\- Model evaluation and quality monitoring

\- Authentication and API rate limiting



\## Security Considerations



Environment files, credentials, model weights and

temporary files are excluded from version control.



Users should configure their own environment variables

before deploying the application.



\## Author



\*\*Abhijit Hussain Hazarika\*\*



Technology Leader | Digital Banking | AI Engineering |

PMP | PSM I | AWS Certified AI Practitioner



\[LinkedIn](https://www.linkedin.com/in/abhijit-hazarika01082026n)



\## Disclaimer



This project is an independent personal learning and

engineering initiative exploring practical LLMOps

implementation. It does not represent any employer's

proprietary technology or production systems.

