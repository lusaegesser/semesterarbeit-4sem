FROM ghcr.io/actions/actions-runner@sha256:c42d2486c3e48af611257202bf1616cceaa916d5b56d5a1c84a5a138d206e84f
USER root
RUN apt-get update && apt-get install -y --no-install-recommends python3 curl ca-certificates \
    && rm -rf /var/lib/apt/lists/* && rm -f /usr/bin/sudo /etc/sudoers.d/runner
RUN cd /tmp \
    && curl -fsSLO https://dl.k8s.io/release/v1.36.1/bin/linux/amd64/kubectl \
    && curl -fsSLO https://dl.k8s.io/release/v1.36.1/bin/linux/amd64/kubectl.sha256 \
    && echo "$(cat kubectl.sha256)  kubectl" | sha256sum -c - \
    && install -m 0755 kubectl /usr/local/bin/kubectl \
    && curl -fsSLO https://get.helm.sh/helm-v3.22.2-linux-amd64.tar.gz \
    && curl -fsSLO https://get.helm.sh/helm-v3.22.2-linux-amd64.tar.gz.sha256sum \
    && sha256sum -c helm-v3.22.2-linux-amd64.tar.gz.sha256sum \
    && tar -xzf helm-v3.22.2-linux-amd64.tar.gz \
    && install -m 0755 linux-amd64/helm /usr/local/bin/helm \
    && rm -rf /tmp/kubectl* /tmp/helm-* /tmp/linux-amd64
COPY job-started.py /opt/setflow/job-started.py
COPY job-started.sh /opt/setflow/job-started.sh
COPY access-probe.py /opt/setflow/access-probe.py
COPY deployment.py /opt/setflow/deployment.py
RUN chmod -R 0555 /opt/setflow && usermod -G runner runner
ENV ACTIONS_RUNNER_HOOK_JOB_STARTED="/opt/setflow/job-started.sh"
ENV KUBECONFIG="/home/runner/.kube/config"
USER runner
WORKDIR /home/runner
CMD ["sleep", "infinity"]
