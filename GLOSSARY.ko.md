# 용어집

레슨의 핵심 용어를 알파벳순으로 모았습니다. 그 용어를 처음 소개하는 레슨이 함께 있습니다.

| Term | Meaning | Lesson |
|---|---|---|
| **Activation** | 각 unit에 거는 휘어짐입니다(예: tanh). 층을 쌓아도 곡선을 배울 수 있게 합니다. | [06-01](phases/06-deep-learning/01-a-neural-network-from-scratch/docs/ko.md) |
| **Agent** | 행동을 고르는 학습자입니다. | [05-04](phases/05-machine-learning/04-learning-by-reward/docs/ko.md) |
| **Agent loop** | 모델이 도구를 고르고 결과를 보고 끝날 때까지 되풀이하는 순환입니다. | [18-05](phases/18-real-world-ai-projects/05-a-research-agent/docs/ko.md) |
| **AI governance** | 조직이 AI 시스템을 승인하고 감시하고 고칠 때 쓰는 규칙과 역할과 기록입니다. | [17-03](phases/17-ai-security-and-governance/03-red-teams-and-rules/docs/ko.md) |
| **Alert threshold** | 이 점수를 넘으면 monitor가 경보를 울리는 기준선입니다. | [15-02](phases/15-mlops-and-llmops/02-watch-for-drift/docs/ko.md) |
| **All-reduce** | 모든 GPU가 모든 gradient의 평균을 갖게 되는 단계입니다. | [16-02](phases/16-ai-infrastructure-and-deployment/02-gpus-and-many-machines/docs/ko.md) |
| **Allowlist** | 허용된 도구 이름과 인자 이름의 짧은 목록입니다. 목록에 없으면 거절합니다. | [17-01](phases/17-ai-security-and-governance/01-prompt-injection-and-guardrails/docs/ko.md) |
| **API** | 프로그램이 서비스에 요청을 보내고 응답을 받는 약속된 방식입니다. | [03-03](phases/03-python-for-ai/03-a-first-model-behind-an-api/docs/ko.md) |
| **API key** | 호출자가 자신을 증명하려고 보내는 길고 무작위인 비밀 문자열입니다. 서버는 그 hash만 보관합니다. | [14-03](phases/14-ai-backend-and-api-development/03-keys-and-queues/docs/ko.md) |
| **Array** | 같은 종류의 숫자를 정해진 shape의 격자로 늘어놓은 덩어리입니다. | [03-01](phases/03-python-for-ai/01-arrays-that-think-in-bulk/docs/ko.md) |
| **Attention** | 앞의 모든 항목을 가중치로 한 번에 보는 방법으로 먼 낱말도 한 걸음 거리가 됩니다. | [06-03](phases/06-deep-learning/03-memory-in-sequences/docs/ko.md) |
| **Autograd** | 모든 연산을 기록한 다음 그 기록을 거꾸로 따라가며 모든 gradient를 구하는 코드입니다. | [06-04](phases/06-deep-learning/04-autograd-and-gpus/docs/ko.md) |
| **Autoscaling** | 부하가 변하면 instance를 켜고 끄는 일입니다. | [16-03](phases/16-ai-infrastructure-and-deployment/03-sizing-for-the-cloud/docs/ko.md) |
| **Axis** | 연산이 진행되는 방향입니다. 예를 들어 행을 따라 내려가는 방향입니다. | [03-01](phases/03-python-for-ai/01-arrays-that-think-in-bulk/docs/ko.md) |
| **Background job** | 저장해 두었다가 응답 뒤에 처리하는 느린 일이라서 호출자가 기다리지 않습니다. | [14-03](phases/14-ai-backend-and-api-development/03-keys-and-queues/docs/ko.md) |
| **Backpropagation** | chain rule을 거꾸로 돌려 모든 weight에 잘못의 몫을 나눠 주는 방법입니다. | [06-01](phases/06-deep-learning/01-a-neural-network-from-scratch/docs/ko.md) |
| **Base rate** | 검사하기 전에 그 일이 얼마나 흔한지입니다. 전체 메일 중 스팸의 비율이 그 예입니다. | [01-03](phases/01-mathematics-and-foundations/03-chance-and-counting/docs/ko.md) |
| **Baseline** | 평균만 말하는 것처럼 진짜 모델이 이겨야 하는 단순한 추측입니다. | [05-01](phases/05-machine-learning/01-fit-a-line-draw-a-boundary/docs/ko.md) |
| **Batching** | 요청 여러 개를 모델 호출 한 번으로 처리하는 것입니다. | [16-01](phases/16-ai-infrastructure-and-deployment/01-containers-and-serving/docs/ko.md) |
| **Big-O** | 자료가 늘 때 걸음 수가 얼마나 늘어나는지입니다. 상수라면 늘지 않습니다. | [02-01](phases/02-programming-fundamentals/01-python-and-data-structures/docs/ko.md) |
| **BM25** | 글에 들어 있는 드문 낱말에 점수를 더 주고 긴 글에는 보너스를 깎는 키워드 점수입니다. | [10-02](phases/10-rag-systems/02-retrieve-and-rerank/docs/ko.md) |
| **BPE** | byte-pair encoding입니다. 가장 흔한 이웃 쌍을 거듭 이어 붙여 token을 만듭니다. | [07-01](phases/07-natural-language-processing/01-tokens-and-embeddings/docs/ko.md) |
| **Branch** | 한 commit을 가리키며 옮길 수 있는 이름표입니다. | [02-03](phases/02-programming-fundamentals/03-git-and-the-shell/docs/ko.md) |
| **Broadcasting** | 작은 배열을 큰 배열에 맞춰 늘려서 함께 계산하게 하는 것입니다. | [03-01](phases/03-python-for-ai/01-arrays-that-think-in-bulk/docs/ko.md) |
| **Canary** | prompt에 넣어 둔 비밀 표시 문자열입니다. 답에 나타나면 그 prompt가 샌 것입니다. | [17-03](phases/17-ai-security-and-governance/03-red-teams-and-rules/docs/ko.md) |
| **Chain** | 항상 같은 순서로 실행되고 각 단계가 결과를 다음 단계에 넘기는 단계들의 줄입니다. | [12-01](phases/12-ai-frameworks-and-libraries/01-chains-and-graphs/docs/ko.md) |
| **Chunk** | 문서에서 잘라 낸 짧은 조각입니다. 질문과 비교하기 쉽고 prompt에 넣을 수 있을 만큼 작습니다. | [10-01](phases/10-rag-systems/01-chunk-and-embed/docs/ko.md) |
| **CI** | 코드나 모델이 바뀔 때마다 검사를 자동으로 돌리는 서버입니다. | [15-03](phases/15-mlops-and-llmops/03-gate-every-release/docs/ko.md) |
| **Citation** | 답이 나온 문서와 chunk 번호를 가리키는 표시입니다. | [18-02](phases/18-real-world-ai-projects/02-a-knowledge-assistant/docs/ko.md) |
| **Citation check** | 보고서의 모든 줄이 쪽을 밝히고 그 쪽의 저장된 인용문을 되풀이하는지 보는 테스트입니다. | [18-05](phases/18-real-world-ai-projects/05-a-research-agent/docs/ko.md) |
| **Classification** | 합격 여부처럼 범주를 예측합니다. | [05-01](phases/05-machine-learning/01-fit-a-line-draw-a-boundary/docs/ko.md) |
| **Clustering** | 이름표 없이 닮은 정도로 항목을 묶습니다. | [05-02](phases/05-machine-learning/02-finding-groups/docs/ko.md) |
| **Column** | 정확도처럼 이름 하나가 붙은 항목의 모든 값입니다. | [03-02](phases/03-python-for-ai/02-tables-and-plots/docs/ko.md) |
| **Combination** | 순서를 따지지 않고 n개 중에서 k개를 고르는 방법입니다. | [01-03](phases/01-mathematics-and-foundations/03-chance-and-counting/docs/ko.md) |
| **Commit** | 파일의 저장된 스냅샷에 바로 앞 commit을 가리키는 표시가 붙은 것입니다. | [02-03](phases/02-programming-fundamentals/03-git-and-the-shell/docs/ko.md) |
| **Commit id** | 그 파일들의 저장된 버전 하나를 정확히 가리키는 코드입니다. 절대 바뀌지 않습니다. | [12-02](phases/12-ai-frameworks-and-libraries/02-model-hubs-and-servers/docs/ko.md) |
| **Computation graph** | 기록된 단계로 숫자마다 노드가 있고 입력에서 결과로 화살표가 이어집니다. | [06-04](phases/06-deep-learning/04-autograd-and-gpus/docs/ko.md) |
| **Conditional probability** | 다른 일이 일어났다는 것을 알 때 어떤 일이 일어날 확률입니다. 걸러졌을 때 스팸일 확률이 그 예입니다. | [01-03](phases/01-mathematics-and-foundations/03-chance-and-counting/docs/ko.md) |
| **Container** | 필요한 것을 모두 담아 포장한 프로그램으로 기계 안의 다른 프로그램과 분리되어 돌아갑니다. | [16-01](phases/16-ai-infrastructure-and-deployment/01-containers-and-serving/docs/ko.md) |
| **Context window** | 모델이 한 번의 요청에서 읽고 쓸 수 있는 글의 최대 양입니다. prompt와 답을 합친 것입니다. | [08-02](phases/08-large-language-models/02-prompts-and-context-windows/docs/ko.md) |
| **Continuous batching** | batch 전체가 끝나기를 기다리지 않고 답이 끝나는 순간 서버가 그 slot을 다시 채우는 방식입니다. | [12-02](phases/12-ai-frameworks-and-libraries/02-model-hubs-and-servers/docs/ko.md) |
| **Cosine similarity** | 두 vector가 같은 방향을 얼마나 가리키는지를 -1에서 1로 나타낸 값입니다. | [07-01](phases/07-natural-language-processing/01-tokens-and-embeddings/docs/ko.md) |
| **Critic** | 초안을 적어 둔 규칙과 대조해서 어긴 규칙을 모두 나열하는 agent입니다. | [11-03](phases/11-ai-agents/03-many-agents-and-mcp/docs/ko.md) |
| **Cross-validation** | 떼어 놓는 조각을 돌려 가며 점수를 평균냅니다. | [05-03](phases/05-machine-learning/03-honest-scores-and-tuning/docs/ko.md) |
| **Curvature** | loss가 얼마나 급하게 휘는지입니다. 가장 급한 휘어짐이 안전한 learning rate의 상한을 정합니다. | [01-02](phases/01-mathematics-and-foundations/02-gradients-and-descent/docs/ko.md) |
| **Data leakage** | 시험 행의 정보가 학습에 새어 들어가서 점수가 실제보다 좋아 보이는 일입니다. | [04-02](phases/04-data-engineering/02-preprocessing-and-features/docs/ko.md) |
| **Data parallelism** | 모든 GPU가 모델 전체를 갖고 각자의 shard로 학습하는 방식입니다. | [16-02](phases/16-ai-infrastructure-and-deployment/02-gpus-and-many-machines/docs/ko.md) |
| **Dataclass** | 이름 붙은 필드 묶음을 위한 Python class로 반복되는 코드를 대신 써 줍니다. | [02-01](phases/02-programming-fundamentals/01-python-and-data-structures/docs/ko.md) |
| **Denoiser** | 노이즈가 섞인 입력에서 어느 부분이 노이즈인지 짐작하는 모델입니다. | [09-02](phases/09-generative-ai/02-diffusion-from-noise/docs/ko.md) |
| **Determinant** | 행렬이 넓이를 몇 배로 바꾸는지입니다. 0이면 판이 납작하게 눌린 것입니다. | [01-01](phases/01-mathematics-and-foundations/01-vectors-and-matrices/docs/ko.md) |
| **Dict** | key에서 value로 가는 표입니다. 아무리 커져도 key 하나를 찾는 데 한 걸음쯤 걸립니다. | [02-01](phases/02-programming-fundamentals/01-python-and-data-structures/docs/ko.md) |
| **Dimension table** | 사용자처럼 fact가 가리키는 이름을 담은 작은 표입니다. | [04-03](phases/04-data-engineering/03-pipelines-and-warehouses/docs/ko.md) |
| **Discount (gamma)** | 한 걸음 뒤의 보상이 지금 얼마의 값인지 정합니다. | [05-04](phases/05-machine-learning/04-learning-by-reward/docs/ko.md) |
| **Distribution** | 한 열의 값이 어떻게 퍼져 있는지입니다. | [03-02](phases/03-python-for-ai/02-tables-and-plots/docs/ko.md) |
| **Drift** | 모델이 받는 입력이 학습할 때 본 입력과 달라지는 변화입니다. | [15-02](phases/15-mlops-and-llmops/02-watch-for-drift/docs/ko.md) |
| **Duplicate** | 똑같이 반복된 행입니다. 사본을 모두 두면 사실 하나가 두 번 세어집니다. | [04-01](phases/04-data-engineering/01-collect-and-clean/docs/ko.md) |
| **Edge** | 다음에 어느 node가 실행될지 알려 주는 연결입니다. 고정할 수도 있고 state를 보고 고를 수도 있습니다. | [12-01](phases/12-ai-frameworks-and-libraries/01-chains-and-graphs/docs/ko.md) |
| **Eigenvalue** | eigenvector가 몇 배로 길어져 나오는지입니다. 음수이면 방향도 뒤집힙니다. | [01-01](phases/01-mathematics-and-foundations/01-vectors-and-matrices/docs/ko.md) |
| **Eigenvector** | 행렬이 늘리기만 하는 방향입니다. 화살표가 돌아가지 않고 같은 직선 위에 나옵니다. | [01-01](phases/01-mathematics-and-foundations/01-vectors-and-matrices/docs/ko.md) |
| **ELT** | extract, load, transform입니다. 원본을 먼저 저장하고 데이터베이스 안에서 SQL로 모양을 바꿉니다. | [04-03](phases/04-data-engineering/03-pipelines-and-warehouses/docs/ko.md) |
| **Embedding** | token을 나타내는 짧은 숫자 목록으로 비슷한 token이 가까이 놓이게 배치합니다. | [07-01](phases/07-natural-language-processing/01-tokens-and-embeddings/docs/ko.md) |
| **Endpoint** | 주소와 method를 합친 것으로 핸들러 하나가 답하며 예를 들면 예측 만들기입니다. | [14-01](phases/14-ai-backend-and-api-development/01-a-model-behind-rest/docs/ko.md) |
| **Entity tagging** | 낱말마다 사람, 장소, 해당 없음 같은 태그를 붙이는 일입니다. | [07-03](phases/07-natural-language-processing/03-classify-tag-and-search/docs/ko.md) |
| **ETL** | extract, transform, load입니다. 코드에서 먼저 모양을 바꾸고 결과만 저장합니다. | [04-03](phases/04-data-engineering/03-pipelines-and-warehouses/docs/ko.md) |
| **Evaluation** | 정답을 아는 사례에 prompt를 돌려 몇 개나 맞히는지 세는 일입니다. | [08-02](phases/08-large-language-models/02-prompts-and-context-windows/docs/ko.md) |
| **Experiment tracking** | 실행마다 설정과 사용한 데이터와 얻은 점수를 적어 두는 일입니다. | [15-01](phases/15-mlops-and-llmops/01-track-and-version/docs/ko.md) |
| **Explained variance** | 한 방향이 담은 퍼짐의 비율입니다. | [05-02](phases/05-machine-learning/02-finding-groups/docs/ko.md) |
| **Exploration** | 더 나은 것을 찾으려고 가끔 무작위로 행동해 보는 일입니다. | [05-04](phases/05-machine-learning/04-learning-by-reward/docs/ko.md) |
| **Fact table** | 하루 지출처럼 측정된 사건이나 합계를 담은 표입니다. | [04-03](phases/04-data-engineering/03-pipelines-and-warehouses/docs/ko.md) |
| **Faithfulness** | 답변의 문장 가운데 찾아 온 글이 뒷받침하는 문장의 비율입니다. 사실인지가 아니라 근거가 있는지를 봅니다. | [10-03](phases/10-rag-systems/03-is-the-answer-right/docs/ko.md) |
| **Fallback** | 검사가 실패했을 때 시스템이 대신 내보내는 안전한 고정 답입니다. | [17-01](phases/17-ai-security-and-governance/01-prompt-injection-and-guardrails/docs/ko.md) |
| **Feature engineering** | 나이 45 이상인지 알려 주는 표시처럼 기존 열로 새 열을 만듭니다. | [04-02](phases/04-data-engineering/02-preprocessing-and-features/docs/ko.md) |
| **Feature map** | kernel이 창 위치마다 낸 점수를 모아 놓은 격자입니다. | [06-02](phases/06-deep-learning/02-convolutions/docs/ko.md) |
| **Fine-tuning** | 미리 훈련된 모델을 내 예시로 더 훈련해서 스타일이나 작업을 배우게 하는 일입니다. | [08-03](phases/08-large-language-models/03-fine-tune-and-shrink/docs/ko.md) |
| **First-token wait** | 읽는 사람이 답의 첫 조각을 보기까지 걸리는 시간입니다. | [14-02](phases/14-ai-backend-and-api-development/02-streaming-tokens/docs/ko.md) |
| **Forward process** | schedule에 따라 노이즈를 더해서 원본이 거의 남지 않을 때까지 가는 과정입니다. | [09-02](phases/09-generative-ai/02-diffusion-from-noise/docs/ko.md) |
| **Frame** | WebSocket의 메시지 하나이고 종류와 길이를 알려 주는 작은 머리말이 붙습니다. | [14-02](phases/14-ai-backend-and-api-development/02-streaming-tokens/docs/ko.md) |
| **Gate** | 무언가를 얼마나 통과시킬지 나타내는 0과 1 사이의 숫자입니다. | [06-03](phases/06-deep-learning/03-memory-in-sequences/docs/ko.md) |
| **Gold passage** | 시험 질문의 답이 들어 있다고 사람이 표시해 둔 글입니다. | [10-03](phases/10-rag-systems/03-is-the-answer-right/docs/ko.md) |
| **Golden set** | 모든 모델을 같은 방식으로 채점하려고 고정해 둔 라벨 붙은 예시 모음입니다. | [15-03](phases/15-mlops-and-llmops/03-gate-every-release/docs/ko.md) |
| **GPU** | 작은 연산 줄이 수천 개 있어서 단순한 연산을 여럿 함께 하도록 만든 칩입니다. | [06-04](phases/06-deep-learning/04-autograd-and-gpus/docs/ko.md) |
| **Gradient** | 설정마다 loss가 얼마나 기울어 있는지입니다. 위쪽을 가리키므로 반대로 걸어야 합니다. | [01-02](phases/01-mathematics-and-foundations/02-gradients-and-descent/docs/ko.md) |
| **Gradient descent** | loss가 더 줄지 않을 때까지 기울기를 재고 그 반대로 걷는 일을 되풀이합니다. | [01-02](phases/01-mathematics-and-foundations/02-gradients-and-descent/docs/ko.md) |
| **Greedy decoding** | 다음 token 중 가장 그럴듯한 하나를 언제나 고르는 방법입니다. 빠르지만 되풀이하기 쉽습니다. | [09-01](phases/09-generative-ai/01-sampling-the-next-word/docs/ko.md) |
| **Group by** | 값이 같은 행을 한 더미로 모아 더미마다 결과 하나를 만듭니다. | [02-02](phases/02-programming-fundamentals/02-sql-from-scratch/docs/ko.md) |
| **Guardrail** | 모델 호출 앞뒤에서 입력이나 출력을 걸러 나쁜 것을 막거나 바꾸는 검사입니다. | [17-01](phases/17-ai-security-and-governance/01-prompt-injection-and-guardrails/docs/ko.md) |
| **Hash** | 내용으로 계산한 고정 길이의 지문입니다. 내용이 조금만 달라도 다른 값이 나옵니다. | [02-03](phases/02-programming-fundamentals/03-git-and-the-shell/docs/ko.md) |
| **Headroom** | 측정한 부하보다 더 얹어 두는 여유 용량입니다. | [16-03](phases/16-ai-infrastructure-and-deployment/03-sizing-for-the-cloud/docs/ko.md) |
| **Heap** | 가장 작은 항목이 항상 맨 앞에 오도록 늘어놓은 list입니다. 넣고 빼는 일이 빠릅니다. | [02-01](phases/02-programming-fundamentals/01-python-and-data-structures/docs/ko.md) |
| **Hidden layer** | 최종 추측 전에 입력의 모양을 바꾸는 가운데 줄의 unit들입니다. | [06-01](phases/06-deep-learning/01-a-neural-network-from-scratch/docs/ko.md) |
| **Hidden state** | 순환 신경망이 새 입력을 읽을 때마다 다시 쓰는 메모입니다. | [06-03](phases/06-deep-learning/03-memory-in-sequences/docs/ko.md) |
| **Histogram** | 폭이 같은 구간마다 값이 몇 개인지 세어 막대로 그린 것입니다. | [03-02](phases/03-python-for-ai/02-tables-and-plots/docs/ko.md) |
| **Hit rate at k** | 숨긴 항목이 추천 상위 k개 안에 나오는 사용자의 비율입니다. | [18-04](phases/18-real-world-ai-projects/04-a-recommender/docs/ko.md) |
| **Hold-out** | 추천기를 시험하려고 일부러 데이터에서 숨긴 좋아요 항목입니다. | [18-04](phases/18-real-world-ai-projects/04-a-recommender/docs/ko.md) |
| **Hub** | 모델 파일을 버전이 붙은 폴더에 모아 두고 프로그램이 내려받게 해 주는 웹사이트입니다. | [12-02](phases/12-ai-frameworks-and-libraries/02-model-hubs-and-servers/docs/ko.md) |
| **Hyperparameter** | 다항식 차수처럼 맞추기 전에 고르는 설정입니다. | [05-03](phases/05-machine-learning/03-honest-scores-and-tuning/docs/ko.md) |
| **Idempotent** | 두 번 돌려도 한 번 돌린 것과 결과가 같습니다. | [04-03](phases/04-data-engineering/03-pipelines-and-warehouses/docs/ko.md) |
| **Imputation** | 빈칸을 학습 행의 median 같은 배운 값으로 채우는 일입니다. | [04-02](phases/04-data-engineering/02-preprocessing-and-features/docs/ko.md) |
| **Index** | 행을 하나씩 확인하지 않고 key로 찾게 해 주는 찾기표입니다. | [02-02](phases/02-programming-fundamentals/02-sql-from-scratch/docs/ko.md) |
| **Indirect injection** | 사용자가 입력하지 않고 시스템이 가져온 웹 페이지나 이메일이나 문서에 숨은 injection입니다. | [17-01](phases/17-ai-security-and-governance/01-prompt-injection-and-guardrails/docs/ko.md) |
| **Inertia** | 점에서 자기 중심까지의 거리 제곱의 합입니다. | [05-02](phases/05-machine-learning/02-finding-groups/docs/ko.md) |
| **Instance** | 요청을 처리하려고 빌린 가상 기계 한 대입니다. | [16-03](phases/16-ai-infrastructure-and-deployment/03-sizing-for-the-cloud/docs/ko.md) |
| **Inverted list** | index 안에서 가까운 점들을 묶은 한 그룹이고 중심으로 이름을 붙입니다. | [13-01](phases/13-vector-databases-and-storage/01-a-vector-index-from-scratch/docs/ko.md) |
| **Item-item similarity** | 같은 사용자가 두 항목을 모두 좋아해서 둘이 비슷하다고 매기는 점수입니다. | [18-04](phases/18-real-world-ai-projects/04-a-recommender/docs/ko.md) |
| **Join** | 두 표에서 key 열의 값이 같은 행끼리 이어 붙입니다. | [02-02](phases/02-programming-fundamentals/02-sql-from-scratch/docs/ko.md) |
| **JSON** | 이름 붙은 값을 담는 평범한 텍스트이고 대부분의 요청과 답의 본문에 쓰입니다. | [14-01](phases/14-ai-backend-and-api-development/01-a-model-behind-rest/docs/ko.md) |
| **JSON-RPC** | MCP가 쓰는 메시지 형식입니다. 요청마다 method 이름과 id가 있고 응답이 그 id를 싣습니다. | [11-03](phases/11-ai-agents/03-many-agents-and-mcp/docs/ko.md) |
| **k-means** | 중심 k개를 놓고 점을 배정한 뒤 중심을 옮기는 일을 반복합니다. | [05-02](phases/05-machine-learning/02-finding-groups/docs/ko.md) |
| **Kernel** | 이미지 위를 밀리는 작은 weight 격자입니다. 모델이 배우는 것이 이 숫자들입니다. | [06-02](phases/06-deep-learning/02-convolutions/docs/ko.md) |
| **Key** | token이 무엇을 내놓는지 나타내며 query와 맞춰 보는 vector입니다. | [07-02](phases/07-natural-language-processing/02-attention/docs/ko.md) |
| **KV cache** | 모델이 이미 읽은 내용을 담아 두는 메모리라서 새 token마다 다시 읽지 않아도 됩니다. | [12-02](phases/12-ai-frameworks-and-libraries/02-model-hubs-and-servers/docs/ko.md) |
| **Latency** | 요청을 보내고 답을 받을 때까지 걸리는 시간입니다. | [16-01](phases/16-ai-infrastructure-and-deployment/01-containers-and-serving/docs/ko.md) |
| **Learning rate** | 기울기 한 단위당 얼마나 걸을지입니다. 흔히 lr로 씁니다. | [01-02](phases/01-mathematics-and-foundations/02-gradients-and-descent/docs/ko.md) |
| **Lease** | 한 작업자가 작업을 소유하는 시간 제한입니다. 시간이 지나면 작업은 다시 풀립니다. | [14-03](phases/14-ai-backend-and-api-development/03-keys-and-queues/docs/ko.md) |
| **List** | 항목을 순서대로 담은 것입니다. 하나를 찾으려면 하나씩 확인해야 합니다. | [02-01](phases/02-programming-fundamentals/01-python-and-data-structures/docs/ko.md) |
| **Logit** | 모델이 다음에 올 수 있는 token마다 매기는 원점수입니다. 높을수록 더 그럴듯합니다. | [08-01](phases/08-large-language-models/01-how-a-gpt-writes/docs/ko.md) |
| **Long-term memory** | 대화 밖에 저장한 사실입니다. 질문에 필요할 때 agent가 찾아봅니다. | [11-02](phases/11-ai-agents/02-memory-and-planning/docs/ko.md) |
| **LoRA** | 모델을 얼려 두고 작은 행렬 두 개를 훈련해서 그 곱을 큰 행렬에 더하는 fine-tuning입니다. | [08-03](phases/08-large-language-models/03-fine-tune-and-shrink/docs/ko.md) |
| **Loss** | 모델이 얼마나 틀렸는지를 나타내는 숫자 하나입니다. 학습은 이 값을 작게 만들려고 합니다. | [01-02](phases/01-mathematics-and-foundations/02-gradients-and-descent/docs/ko.md) |
| **LSTM** | 기억 칸 둘레에 forget gate, input gate, output gate를 둔 순환 셀입니다. | [06-03](phases/06-deep-learning/03-memory-in-sequences/docs/ko.md) |
| **Matrix** | 숫자를 격자로 늘어놓은 것으로 들어오는 모든 vector를 정해진 규칙 하나로 다른 vector로 바꿉니다. | [01-01](phases/01-mathematics-and-foundations/01-vectors-and-matrices/docs/ko.md) |
| **Matrix factorization** | 좋아요 행렬을 사용자와 항목의 작은 숨은 요인으로 쪼갠 뒤 그 요인으로 점수를 다시 만드는 방법입니다. | [18-04](phases/18-real-world-ai-projects/04-a-recommender/docs/ko.md) |
| **MCP** | Model Context Protocol입니다. agent가 서버의 tool 목록을 보고 부르는 표준 방식입니다. | [11-03](phases/11-ai-agents/03-many-agents-and-mcp/docs/ko.md) |
| **Message history** | 앱이 새 질문마다 모델에게 보내는 이전 메시지 목록입니다. | [18-01](phases/18-real-world-ai-projects/01-a-chatbot/docs/ko.md) |
| **Metadata filter** | 사이즈나 날짜처럼 항목의 라벨에 거는 규칙으로 모든 결과가 통과해야 합니다. | [13-02](phases/13-vector-databases-and-storage/02-filters-storage-and-choice/docs/ko.md) |
| **Missing value** | 쓸 수 있는 답이 없는 칸입니다. 비워 두고 0으로 바꾸지 않습니다. | [04-01](phases/04-data-engineering/01-collect-and-clean/docs/ko.md) |
| **Model registry** | 저장한 모델마다 이름과 번호 붙은 버전을 주는 목록입니다. | [15-01](phases/15-mlops-and-llmops/01-track-and-version/docs/ko.md) |
| **MRR** | 순위 역수의 평균입니다. 질문마다 gold passage 순위로 1을 나눈 값을 구해 평균을 냅니다. | [10-03](phases/10-rag-systems/03-is-the-answer-right/docs/ko.md) |
| **Multi-agent system** | 각자 맡은 일이 있는 agent 여럿이 서로에게 일을 넘기는 시스템입니다. | [11-03](phases/11-ai-agents/03-many-agents-and-mcp/docs/ko.md) |
| **Multimodal model** | 글과 소리와 이미지처럼 여러 종류의 입력을 token 한 줄로 읽는 모델 하나입니다. | [09-03](phases/09-generative-ai/03-sound-video-and-mixed-inputs/docs/ko.md) |
| **Nearest neighbour** | 저장된 점 중에서 질의 점과 가장 가까운 점입니다. | [13-01](phases/13-vector-databases-and-storage/01-a-vector-index-from-scratch/docs/ko.md) |
| **Node** | graph의 단계 하나입니다. state를 읽고 갱신한 사본을 돌려줍니다. | [12-01](phases/12-ai-frameworks-and-libraries/01-chains-and-graphs/docs/ko.md) |
| **Noise schedule** | 단계마다 무작위 노이즈를 얼마나 더할지 적은 목록입니다. | [09-02](phases/09-generative-ai/02-diffusion-from-noise/docs/ko.md) |
| **Normalise** | 같은 것에 철자 하나만 씁니다. 도시 이름의 빈칸과 대소문자 차이가 하나의 이름이 됩니다. | [04-01](phases/04-data-engineering/01-collect-and-clean/docs/ko.md) |
| **Note** | 쪽의 주소와 그 쪽에서 가져온 짧은 인용문을 저장한 기록입니다. | [18-05](phases/18-real-world-ai-projects/05-a-research-agent/docs/ko.md) |
| **NULL** | 비어 있는 값입니다. 0이 아니며 이 값과의 비교는 참이 되지 않습니다. | [02-02](phases/02-programming-fundamentals/02-sql-from-scratch/docs/ko.md) |
| **On demand** | instance가 도는 동안만 시간 단위로 값을 내는 방식입니다. | [16-03](phases/16-ai-infrastructure-and-deployment/03-sizing-for-the-cloud/docs/ko.md) |
| **One-hot encoding** | 범주 하나를 범주마다 예 아니오 열 하나로 바꿉니다. | [04-02](phases/04-data-engineering/02-preprocessing-and-features/docs/ko.md) |
| **Open weights** | 훈련된 숫자를 내려받아 직접 돌릴 수 있는 모델입니다. 어떻게 쓸 수 있는지는 license가 정합니다. | [08-03](phases/08-large-language-models/03-fine-tune-and-shrink/docs/ko.md) |
| **Outcome** | 시행 한 번이 끝나는 방식 하나입니다. 주사위 두 개를 한 번 굴린 결과가 그 예입니다. | [01-03](phases/01-mathematics-and-foundations/03-chance-and-counting/docs/ko.md) |
| **Overfitting** | 훈련 행에 너무 꼭 맞춰서 새 행에서는 더 못하는 것입니다. | [05-03](phases/05-machine-learning/03-honest-scores-and-tuning/docs/ko.md) |
| **Overlap** | 이웃한 고정 길이 chunk가 함께 가지는 글입니다. 자르는 자리 근처의 문장이 한쪽에는 온전히 남을 수 있습니다. | [10-01](phases/10-rag-systems/01-chunk-and-embed/docs/ko.md) |
| **Padding** | 창이 가장자리에도 중심을 둘 수 있게 덧붙이는 테두리 픽셀입니다. | [06-02](phases/06-deep-learning/02-convolutions/docs/ko.md) |
| **Parameter** | 모델 안에 학습으로 얻은 숫자 하나입니다. 개수를 세면 모델이 차지하는 메모리를 알 수 있습니다. | [08-01](phases/08-large-language-models/01-how-a-gpt-writes/docs/ko.md) |
| **pass@k** | k번 안에 해결한 과제의 비율입니다. | [18-03](phases/18-real-world-ai-projects/03-a-coding-assistant/docs/ko.md) |
| **Patch** | 이미지에서 잘라 낸 작은 네모 타일을 숫자 한 줄로 펼친 것입니다. | [09-03](phases/09-generative-ai/03-sound-video-and-mixed-inputs/docs/ko.md) |
| **PCA** | 데이터가 가장 넓게 퍼진 방향을 찾습니다. | [05-02](phases/05-machine-learning/02-finding-groups/docs/ko.md) |
| **Personal data** | 이름이나 이메일이나 전화번호처럼 사람을 알아볼 수 있는 정보입니다. | [17-02](phases/17-ai-security-and-governance/02-privacy-and-model-security/docs/ko.md) |
| **Pickle** | 객체를 저장하는 Python의 파일 형식입니다. 불러올 때 안에 든 코드가 실행될 수 있습니다. | [17-02](phases/17-ai-security-and-governance/02-privacy-and-model-security/docs/ko.md) |
| **Pinned fact** | 앱이 직접 저장해 두었다가 매 호출마다 system prompt에 붙이는 사실입니다. | [18-01](phases/18-real-world-ai-projects/01-a-chatbot/docs/ko.md) |
| **Pipe** | 한 명령의 출력을 다음 명령의 입력으로 보내는 연결입니다. | [02-03](phases/02-programming-fundamentals/03-git-and-the-shell/docs/ko.md) |
| **Plan** | 단계의 목록입니다. 어떤 단계는 다른 단계가 먼저 끝나야 합니다. | [11-02](phases/11-ai-agents/02-memory-and-planning/docs/ko.md) |
| **Pooling** | 작은 블록마다 가장 센 점수만 남겨서 지도를 줄이는 방법입니다. | [06-02](phases/06-deep-learning/02-convolutions/docs/ko.md) |
| **Popularity baseline** | 모든 사용자에게 전체에서 좋아요를 가장 많이 받은 항목을 보여 주는 추천기입니다. | [18-04](phases/18-real-world-ai-projects/04-a-recommender/docs/ko.md) |
| **Post-filter** | 먼저 검색하고 규칙을 통과하지 못한 결과를 나중에 버립니다. | [13-02](phases/13-vector-databases-and-storage/02-filters-storage-and-choice/docs/ko.md) |
| **Pre-filter** | 먼저 규칙을 적용하고 통과한 항목 안에서만 검색합니다. | [13-02](phases/13-vector-databases-and-storage/02-filters-storage-and-choice/docs/ko.md) |
| **Probability** | 어떤 일이 얼마나 일어날 만한지를 0(절대 아님)부터 1(항상)까지로 나타낸 값입니다. | [01-03](phases/01-mathematics-and-foundations/03-chance-and-counting/docs/ko.md) |
| **Probe count** | 검색이 몇 개의 list를 열어 보는지입니다. 많이 열수록 더 많이 찾지만 일도 늘어납니다. | [13-01](phases/13-vector-databases-and-storage/01-a-vector-index-from-scratch/docs/ko.md) |
| **Prompt** | 모델에 주는 글입니다. 지시와 예시와 질문이 들어 있습니다. | [08-02](phases/08-large-language-models/02-prompts-and-context-windows/docs/ko.md) |
| **Prompt injection** | 모델이 하는 일을 바꾸려는 명령이 담긴 글입니다. | [17-01](phases/17-ai-security-and-governance/01-prompt-injection-and-guardrails/docs/ko.md) |
| **PSI** | 분포 하나가 다른 분포에서 얼마나 움직였는지 나타내는 점수입니다. 0이면 같고 클수록 멀리 떨어진 것입니다. | [15-02](phases/15-mlops-and-llmops/02-watch-for-drift/docs/ko.md) |
| **Q-value** | 어떤 상태에서 어떤 행동을 했을 때 기대되는 앞으로의 보상 총합입니다. | [05-04](phases/05-machine-learning/04-learning-by-reward/docs/ko.md) |
| **Quantization** | 가중치마다 더 적은 비트로 저장하는 일입니다. 메모리는 아끼지만 반올림 오차가 생깁니다. | [08-03](phases/08-large-language-models/03-fine-tune-and-shrink/docs/ko.md) |
| **Query** | 한 token이 무엇을 찾는지 나타내는 vector입니다. | [07-02](phases/07-natural-language-processing/02-attention/docs/ko.md) |
| **Rank fusion** | 순위 목록을 합치는 방법입니다. 문서는 자기가 나온 목록마다 (60 더하기 순위)분의 1을 얻습니다. | [10-02](phases/10-rag-systems/02-retrieve-and-rerank/docs/ko.md) |
| **Readiness check** | 모델을 다 불러오기 전에는 복사본에 트래픽을 보내지 않게 하는 검사입니다. | [16-01](phases/16-ai-infrastructure-and-deployment/01-containers-and-serving/docs/ko.md) |
| **Recall** | 실제 class 1 행 중 모델이 찾아낸 비율입니다. | [05-01](phases/05-machine-learning/01-fit-a-line-draw-a-boundary/docs/ko.md) |
| **Recall at k** | 답이 되는 글이 상위 k개 chunk 안에 들어 있는 질문의 비율입니다. | [18-02](phases/18-real-world-ai-projects/02-a-knowledge-assistant/docs/ko.md) |
| **Recall@k** | 시험 질문 가운데 gold passage가 상위 k개 안에 든 비율입니다. | [10-03](phases/10-rag-systems/03-is-the-answer-right/docs/ko.md) |
| **Red teaming** | 다른 사람이 찾기 전에 내 시스템을 일부러 공격해 실패를 찾는 일입니다. | [17-03](phases/17-ai-security-and-governance/03-red-teams-and-rules/docs/ko.md) |
| **Redaction** | 글을 기록하거나 다른 곳으로 보내기 전에 개인 정보를 라벨로 바꾸는 일입니다. | [17-02](phases/17-ai-security-and-governance/02-privacy-and-model-security/docs/ko.md) |
| **Reference data** | 실시간 요청을 비교할 기준이 되는 학습 시점의 표본입니다. | [15-02](phases/15-mlops-and-llmops/02-watch-for-drift/docs/ko.md) |
| **Regression** | 점수처럼 숫자를 예측합니다. | [05-01](phases/05-machine-learning/01-fit-a-line-draw-a-boundary/docs/ko.md) |
| **Release gate** | 후보가 baseline보다 점수가 나쁘면 릴리스를 막는 검사입니다. | [15-03](phases/15-mlops-and-llmops/03-gate-every-release/docs/ko.md) |
| **Replica** | 같은 container image로 시작한 서비스의 실행 중인 복사본 하나입니다. | [16-01](phases/16-ai-infrastructure-and-deployment/01-containers-and-serving/docs/ko.md) |
| **Reproducible** | 같은 설정과 같은 데이터로 다시 돌렸을 때 같은 결과가 나오는 성질입니다. | [15-01](phases/15-mlops-and-llmops/01-track-and-version/docs/ko.md) |
| **Request** | client가 모델에 무언가를 물으려고 보내는 메시지입니다. | [03-03](phases/03-python-for-ai/03-a-first-model-behind-an-api/docs/ko.md) |
| **Reranker** | 질문과 글 하나를 함께 읽고 그 짝에 점수를 매기는 두 번째 모델입니다. 상위 몇 개에만 씁니다. | [10-02](phases/10-rag-systems/02-retrieve-and-rerank/docs/ko.md) |
| **Reserved** | 하루 24시간 값을 내기로 하고 시간당 가격을 낮춘 방식입니다. | [16-03](phases/16-ai-infrastructure-and-deployment/03-sizing-for-the-cloud/docs/ko.md) |
| **Response** | 되돌려 보내는 메시지로 답이나 오류가 들어 있습니다. | [03-03](phases/03-python-for-ai/03-a-first-model-behind-an-api/docs/ko.md) |
| **Retrieval** | 질문의 embedding과 가장 가까운 embedding을 가진 chunk를 고르는 일입니다. | [18-02](phases/18-real-world-ai-projects/02-a-knowledge-assistant/docs/ko.md) |
| **Retry** | 실패한 단계를 포기하기 전에 다시 실행하는 것입니다. | [11-02](phases/11-ai-agents/02-memory-and-planning/docs/ko.md) |
| **Reverse process** | 순수한 노이즈에서 시작해 단계마다 denoiser로 조금씩 노이즈를 지워 새 sample을 만드는 과정입니다. | [09-02](phases/09-generative-ai/02-diffusion-from-noise/docs/ko.md) |
| **Reward** | 행동 뒤에 세상이 주는 숫자입니다. | [05-04](phases/05-machine-learning/04-learning-by-reward/docs/ko.md) |
| **Risk register** | 위험마다 대책과 담당자와 검토 날짜를 적은 표입니다. | [17-03](phases/17-ai-security-and-governance/03-red-teams-and-rules/docs/ko.md) |
| **RNN** | 시퀀스의 항목마다 같은 단계를 되풀이하면서 hidden state를 넘겨 가는 네트워크입니다. | [06-03](phases/06-deep-learning/03-memory-in-sequences/docs/ko.md) |
| **robots.txt** | 사이트가 자동 방문자에게 허용하는 경로를 적어 둔 파일입니다. 예의 바른 수집기는 가장 먼저 읽습니다. | [04-01](phases/04-data-engineering/01-collect-and-clean/docs/ko.md) |
| **Round cap** | 작성자와 critic이 주고받을 수 있는 횟수의 하드 상한입니다. | [11-03](phases/11-ai-agents/03-many-agents-and-mcp/docs/ko.md) |
| **Run** | 한 가지 설정으로 한 번 해 보는 학습 시도입니다. | [15-01](phases/15-mlops-and-llmops/01-track-and-version/docs/ko.md) |
| **Safe loader** | 파일 속 코드 참조를 모두 거절해서 평범한 데이터만 통과시키는 loader입니다. | [17-02](phases/17-ai-security-and-governance/02-privacy-and-model-security/docs/ko.md) |
| **Sandbox** | 모델이 만질 수 있는 폴더 복사본이고 그 밖의 경로는 모두 거절합니다. | [18-03](phases/18-real-world-ai-projects/03-a-coding-assistant/docs/ko.md) |
| **Schema** | tool의 이름과 인자를 자료형과 함께 적은 설명입니다. 모델이 바르게 요청하도록 보여 줍니다. | [11-01](phases/11-ai-agents/01-the-agent-loop/docs/ko.md) |
| **Selectivity** | filter를 통과하는 항목의 비율입니다. 비율이 작으면 엄격한 filter입니다. | [13-02](phases/13-vector-databases-and-storage/02-filters-storage-and-choice/docs/ko.md) |
| **Semantic search** | 같은 낱말이 아니라 뜻으로 문서를 찾는 일이며 보통 embedding을 씁니다. | [07-03](phases/07-natural-language-processing/03-classify-tag-and-search/docs/ko.md) |
| **Server-Sent Events** | 평범한 웹 요청 위에서 서버가 브라우저로 글 event를 한 방향으로 흘려보내는 방식입니다. | [14-02](phases/14-ai-backend-and-api-development/02-streaming-tokens/docs/ko.md) |
| **Shape** | 숫자 격자의 행과 열 등이 몇 개인지를 (6, 2)처럼 묶음으로 적은 것입니다. | [03-01](phases/03-python-for-ai/01-arrays-that-think-in-bulk/docs/ko.md) |
| **Shard** | GPU 하나가 맡는 batch의 한 조각입니다. | [16-02](phases/16-ai-infrastructure-and-deployment/02-gpus-and-many-machines/docs/ko.md) |
| **Shell** | bash처럼 명령을 입력하는 프로그램입니다. | [02-03](phases/02-programming-fundamentals/03-git-and-the-shell/docs/ko.md) |
| **Short-term memory** | 모델의 창 안에 들어가는 최근 메시지입니다. 오래된 것은 밀려납니다. | [11-02](phases/11-ai-agents/02-memory-and-planning/docs/ko.md) |
| **Slice** | 드문 입력처럼 공통된 성질을 가진 예시 묶음으로 따로 채점합니다. | [15-03](phases/15-mlops-and-llmops/03-gate-every-release/docs/ko.md) |
| **Slot** | 실행 중인 batch에서 모델이 답 하나를 쓰는 자리 하나입니다. | [12-02](phases/12-ai-frameworks-and-libraries/02-model-hubs-and-servers/docs/ko.md) |
| **Span** | "predict"처럼 요청의 한 단계를 재서 걸린 시간과 함께 남긴 기록입니다. | [15-02](phases/15-mlops-and-llmops/02-watch-for-drift/docs/ko.md) |
| **Spectrogram** | 소리를 짧게 자른 조각마다 음높이별 세기가 얼마인지 보여 주는 그림입니다. | [09-03](phases/09-generative-ai/03-sound-video-and-mixed-inputs/docs/ko.md) |
| **Speedup** | 한 단계가 GPU 하나일 때보다 몇 배 빠른지를 나타냅니다. | [16-02](phases/16-ai-infrastructure-and-deployment/02-gpus-and-many-machines/docs/ko.md) |
| **Standardisation** | 열을 평균 0 퍼짐 1로 옮겨서 모든 열이 같은 눈금을 쓰게 합니다. | [04-02](phases/04-data-engineering/02-preprocessing-and-features/docs/ko.md) |
| **Standardize** | 열마다 평균을 0으로 퍼짐을 같게 맞춰서 어느 열도 독차지하지 못하게 합니다. | [03-01](phases/03-python-for-ai/01-arrays-that-think-in-bulk/docs/ko.md) |
| **State** | 질문과 지금까지의 답과 아직 빠진 것처럼 한 번의 실행이 함께 보는 공유 메모입니다. | [12-01](phases/12-ai-frameworks-and-libraries/01-chains-and-graphs/docs/ko.md) |
| **Status code** | 응답에 담겨 일이 어떻게 되었는지 알려 주는 숫자입니다. 성공은 200이고 입력 문제는 422입니다. | [03-03](phases/03-python-for-ai/03-a-first-model-behind-an-api/docs/ko.md) |
| **Step cap** | 한 번의 실행에서 도구를 부를 수 있는 횟수의 고정 상한입니다. | [18-05](phases/18-real-world-ai-projects/05-a-research-agent/docs/ko.md) |
| **Step limit** | 프로그램이 멈추기 전에 루프가 돌 수 있는 횟수의 하드 상한입니다. | [11-01](phases/11-ai-agents/01-the-agent-loop/docs/ko.md) |
| **Streaming** | 답이 만들어지는 대로 단어씩 화면에 보내는 일입니다. | [18-01](phases/18-real-world-ai-projects/01-a-chatbot/docs/ko.md) |
| **Stride** | 창이 점수 하나를 내고 나서 몇 픽셀 움직이는지입니다. | [06-02](phases/06-deep-learning/02-convolutions/docs/ko.md) |
| **Supply chain** | 내 코드가 돌기 전에 내려받아 믿게 되는 모델 파일이나 데이터셋 같은 모든 것입니다. | [17-02](phases/17-ai-security-and-governance/02-privacy-and-model-security/docs/ko.md) |
| **System prompt** | 이전 메시지와 따로 매 호출에 함께 보내는 고정 지시입니다. | [18-01](phases/18-real-world-ai-projects/01-a-chatbot/docs/ko.md) |
| **Table** | 데이터를 행과 열로 늘어놓은 것으로 행 하나가 기록 하나입니다. | [02-02](phases/02-programming-fundamentals/02-sql-from-scratch/docs/ko.md) |
| **Temperature** | 높이면 다음 token의 확률이 평평해지고 낮추면 뾰족해지는 조절 다이얼입니다. | [08-01](phases/08-large-language-models/01-how-a-gpt-writes/docs/ko.md) |
| **Tensor** | framework가 장치 사이로 옮기는 n차원 숫자 배열입니다. | [06-04](phases/06-deep-learning/04-autograd-and-gpus/docs/ko.md) |
| **Test command** | 앱이 정한 코드 검사용 명령 하나입니다. | [18-03](phases/18-real-world-ai-projects/03-a-coding-assistant/docs/ko.md) |
| **Test set** | 마지막 점수 한 번을 위해 봉인해 둔 행입니다. | [05-03](phases/05-machine-learning/03-honest-scores-and-tuning/docs/ko.md) |
| **TF-IDF** | 한 문서에서 자주 나오지만 전체 문서에서는 드문 낱말일수록 높은 낱말 가중치입니다. | [07-03](phases/07-natural-language-processing/03-classify-tag-and-search/docs/ko.md) |
| **Timeout** | 실행 중인 명령을 멈추게 하는 시간 제한입니다. | [18-03](phases/18-real-world-ai-projects/03-a-coding-assistant/docs/ko.md) |
| **Token** | 모델이 보는 글의 한 조각으로 낱말이나 낱말 일부나 글자 하나입니다. | [07-01](phases/07-natural-language-processing/01-tokens-and-embeddings/docs/ko.md) |
| **Tool** | agent가 부를 수 있는 함수입니다. 날씨 조회가 한 예이고 모델은 이름과 인자로 요청합니다. | [11-01](phases/11-ai-agents/01-the-agent-loop/docs/ko.md) |
| **Top-k** | 가장 그럴듯한 token k개만 남기고 그 안에서 뽑습니다. | [09-01](phases/09-generative-ai/01-sampling-the-next-word/docs/ko.md) |
| **Top-p** | 확률의 합이 p가 될 때까지 가장 그럴듯한 token을 가장 적게 남기고 그 안에서 뽑습니다. | [09-01](phases/09-generative-ai/01-sampling-the-next-word/docs/ko.md) |
| **Trace** | 에이전트가 거친 모든 단계와 돌아온 결과를 남긴 기록입니다. | [18-05](phases/18-real-world-ai-projects/05-a-research-agent/docs/ko.md) |
| **Transformer** | attention과 작은 feed-forward 층을 가진 블록을 쌓은 구조입니다. | [07-02](phases/07-natural-language-processing/02-attention/docs/ko.md) |
| **Trimming** | system message는 남기고 가장 오래된 메시지부터 버려서 대화를 창에 맞추는 일입니다. | [08-02](phases/08-large-language-models/02-prompts-and-context-windows/docs/ko.md) |
| **Validation** | 요청을 쓰기 전에 필드가 모두 있고 형식과 범위가 맞는지 확인하는 일입니다. | [03-03](phases/03-python-for-ai/03-a-first-model-behind-an-api/docs/ko.md) |
| **Validation set** | 설정을 비교하는 데 쓰고 모델을 맞추는 데는 쓰지 않는 행입니다. | [05-03](phases/05-machine-learning/03-honest-scores-and-tuning/docs/ko.md) |
| **Value** | token이 골라졌을 때 넘겨주는 내용입니다. | [07-02](phases/07-natural-language-processing/02-attention/docs/ko.md) |
| **Vector** | 점의 위치나 AI 모델이 낱말 하나에 쓰는 숫자처럼 숫자를 한 줄로 늘어놓은 것입니다. | [01-01](phases/01-mathematics-and-foundations/01-vectors-and-matrices/docs/ko.md) |
| **Vector search** | 질문 vector와 가장 가까운 저장된 vector를 찾는 일입니다. 정확 검색은 전부 점수를 매기고 근사 index는 대부분을 건너뜁니다. | [10-02](phases/10-rag-systems/02-retrieve-and-rerank/docs/ko.md) |
| **Vocabulary** | 모델이 아는 모든 token의 목록으로 token마다 번호가 있습니다. | [07-01](phases/07-natural-language-processing/01-tokens-and-embeddings/docs/ko.md) |
| **WebSocket** | 연결을 계속 열어 두어 양쪽이 아무 때나 메시지를 보낼 수 있게 하는 방식입니다. | [14-02](phases/14-ai-backend-and-api-development/02-streaming-tokens/docs/ko.md) |
| **Worst-group gap** | 가장 좋은 그룹의 정확도에서 가장 나쁜 그룹의 정확도를 뺀 값입니다. | [17-03](phases/17-ai-security-and-governance/03-red-teams-and-rules/docs/ko.md) |
