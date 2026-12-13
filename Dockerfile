# ---- Build ----
FROM mcr.microsoft.com/dotnet/sdk:8.0 AS build
WORKDIR /src
COPY backend/ChatToDashboard.Api/ChatToDashboard.Api.csproj ChatToDashboard.Api/
RUN dotnet restore ChatToDashboard.Api/ChatToDashboard.Api.csproj
COPY backend/ChatToDashboard.Api/ ChatToDashboard.Api/
# نماذج لوحات المتابعة كمجلدات: الـ csproj يقرؤها من ../../templates/dashboards نسبةً إلى مجلد المشروع (/src/ChatToDashboard.Api)
COPY templates/dashboards/ /templates/dashboards/
# ChatToDashboard.Api.csproj embeds IntegrationConnector's source as resources (for
# ConnectorPackager to zip up at download time) without building it as a project — it must
# still be present as a sibling directory for that embed to resolve.
COPY backend/IntegrationConnector/ IntegrationConnector/
RUN dotnet publish ChatToDashboard.Api/ChatToDashboard.Api.csproj -c Release -o /app/publish

# ---- Runtime: one container serving the API and the UI ----
FROM mcr.microsoft.com/dotnet/aspnet:8.0
# Chromium بلا واجهة لتصوير صفحات التصميم على الخادم (نسخة البريد — Rendering/PageRenderService)، مع خطوط عربية
# ولاتينية احتياطية للصفحات التي لا تحمّل خطها. يُكتشف تلقائيًا في /usr/bin/chromium.
RUN apt-get update \
 && apt-get install -y --no-install-recommends chromium fonts-noto-core fonts-liberation \
 && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY --from=build /app/publish .
EXPOSE 8080
ENTRYPOINT ["dotnet", "ChatToDashboard.Api.dll"]
