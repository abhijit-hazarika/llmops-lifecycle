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



\---



\## Application Demonstration



The application demonstrates an end-to-end LLMOps lifecycle

using Qwen2.5, Hugging Face Transformers, FastAPI, Gradio,

Docker and Weights \& Biases.



\### Interactive AI Application



The Gradio interface enables users to interact with the LLM,

configure generation parameters, monitor inference metrics

and submit response feedback.



!\[Gradio Interface](docs/screenshots/01-gradio-interface.webp)



\### User Feedback Mechanism



The application captures user feedback on generated responses

to support response quality evaluation and future improvements.



!\[User Feedback](docs/screenshots/04-gradio-user-feedback.webp)



\---



\## REST API Integration



FastAPI provides a REST-based interface for model inference,

application health checks and feedback collection.



| Method | Endpoint | Description |

|--------|----------|-------------|

| GET | `/` | Application home |

| GET | `/health` | Application health check |

| POST | `/generate` | LLM response generation |

| POST | `/feedback` | User feedback collection |



\### Swagger API Documentation



!\[FastAPI Swagger](docs/screenshots/02-fastapi-swagger.webp)



\### Successful API Execution



The API returns generated responses along with model details,

token consumption and inference latency.



!\[API Response](docs/screenshots/03-api-response.webp)



\---



\## Model Inference Pipeline



The inference pipeline converts user prompts into structured

responses through tokenization, model inference, decoding

and performance metrics calculation.



<p align="center">

&#x20; <img src="docs/screenshots/15-model-inference-flow.webp" width="450" alt="Model Inference Pipeline">

</p>



\---



\## Docker Containerization and Deployment



The application is packaged as a Docker image to provide

a consistent and reproducible execution environment.



\### Docker Image Build



!\[Docker Image Build](docs/screenshots/05-docker-image-build.webp)



\### Application Startup



The container initializes the FastAPI backend, Gradio frontend,

LLM inference engine and monitoring integration.



!\[Application Startup](docs/screenshots/06-docker-application-startup.webp)



\### Resource Utilization



Docker resource monitoring provides visibility into CPU usage,

memory consumption, network activity and container processes.



!\[Docker Resource Utilization](docs/screenshots/12-docker-resource-utilization.webp)



\---



\## LLM Observability and Monitoring



Weights \& Biases is integrated to track application

performance, model inference and user feedback.



\### Monitoring Capabilities



\- Request count and success rate

\- Successful and failed requests

\- Input and output token consumption

\- Total token utilization

\- Model inference latency

\- End-to-end request latency

\- User feedback ratings



\### Monitoring Dashboard



!\[Monitoring Overview](docs/screenshots/07-wandb-monitoring-overview.webp)



\### Token Consumption Metrics



!\[Token Metrics](docs/screenshots/08-wandb-token-metrics.webp)



\### Inference Latency and Feedback Tracking



<table>

&#x20; <tr>

&#x20;   <td align="center">

&#x20;     <b>Inference Latency</b>

&#x20;   </td>

&#x20;   <td align="center">

&#x20;     <b>User Feedback</b>

&#x20;   </td>

&#x20; </tr>

&#x20; <tr>

&#x20;   <td>

&#x20;     <img src="docs/screenshots/09-wandb-latency-metrics.webp" width="400">

&#x20;   </td>

&#x20;   <td>

&#x20;     <img src="docs/screenshots/10-wandb-user-feedback.webp" width="400">

&#x20;   </td>

&#x20; </tr>

</table>



\---



\## Performance Engineering and Load Testing



The application was evaluated under different concurrent

user workloads to assess reliability, response latency,

throughput and resource utilization.



\### Performance Benchmark Results



| Metric | 1 User | 3 Users | 5 Users |

|--------|-------:|--------:|--------:|

| Total Requests | 5 | 9 | 15 |

| Successful Requests | 5 | 9 | 15 |

| Failed Requests | 0 | 0 | 0 |

| Success Rate | 100% | 100% | 100% |

| Average Latency | 6.73s | 20.75s | 36.19s |

| Minimum Latency | 5.87s | 6.63s | 7.00s |

| Maximum Latency | 9.51s | 26.13s | 44.94s |

| Total Tokens | 875 | 1,575 | 2,625 |

| Throughput | - | 0.129 req/s | 0.119 req/s |



\### Concurrent Load Testing Evidence



!\[Concurrent Load Test](docs/screenshots/11-three-user-load-test.webp)



\### Load Testing Monitoring Dashboard



!\[Load Test Monitoring](docs/screenshots/13-wandb-load-test-metrics.webp)



\### Key Performance Observations



\- Achieved a 100% request success rate across the tested workloads.

\- Successfully evaluated up to five concurrent users.

\- No request failures were observed during the recorded tests.

\- Request latency increased as concurrency increased.

\- The difference between inference and request latency suggests

&#x20; potential request queuing under concurrent workloads.

\- Further optimization could include batching, GPU acceleration,

&#x20; quantization and improved inference scheduling.



These results represent local prototype benchmarks and

should not be interpreted as production-scale performance.



\---



\## Responsible AI and Safety Considerations



The application incorporates system-level instructions

intended to encourage supportive and responsible AI responses.



\### Safety Considerations



\- Educational and informational use only.

\- Avoidance of medical diagnosis.

\- Encouragement to seek qualified professional assistance.

\- User-facing limitations and disclaimers.

\- Environment-based credential management.

\- Local model execution.

\- User feedback collection for response evaluation.



\### Responsible AI Behaviour Example



The following example demonstrates the model declining

to provide a medical diagnosis and recommending professional

healthcare assistance.



!\[Responsible AI Testing](docs/screenshots/14-responsible-ai-test.webp)



This example demonstrates observed model behaviour for

one test scenario. It does not establish comprehensive

clinical safety or regulatory compliance.



The application is an educational prototype and is not

a substitute for professional mental health care.



\---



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

