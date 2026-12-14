
pipeline {
    agent any

    environment {
        IMAGE = 'maryem511/certichain-web'
    }

    stages {
        stage('Récupérer le code') {
            steps {
                checkout scm
            }
        }

        stage('Construire') {
            steps {
                sh 'docker build --build-arg VERSION=$GIT_COMMIT -t $IMAGE:$GIT_COMMIT .'
            }
        }

        stage('Publier') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub',
                    usernameVariable: 'DH_USER',
                    passwordVariable: 'DH_TOKEN'
                )]) {
                    sh 'echo $DH_TOKEN | docker login -u $DH_USER --password-stdin'
                    sh 'docker push $IMAGE:$GIT_COMMIT'
                }
            }
        }
    }
}
