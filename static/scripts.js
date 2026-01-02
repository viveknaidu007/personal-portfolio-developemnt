// Fetch projects from the API and display them dynamically
fetch('/api/projects')
    .then(response => {
        if (!response.ok) {
            throw new Error('Network response was not ok');
        }
        return response.json();
    })
    .then(data => {
        console.log('Projects loaded:', data);
        const projectsContainer = document.getElementById('projects');

        if (data.length === 0) {
            projectsContainer.innerHTML = '<p>No projects available.</p>';
            return;
        }

        data.forEach(project => {
            const projectElement = document.createElement('div');
            projectElement.className = "card";
            projectElement.innerHTML = `
                <img src="${project.image_url}" alt="${project.title}">
                <h2>${project.title}</h2>
                <p><strong>Description:</strong> ${project.description}</p>
                <p><strong>Technology:</strong> ${project.technology_used}</p>
            `;
            projectsContainer.appendChild(projectElement);
        });
    })
    .catch(error => {
        console.error('Error fetching projects:', error);
        const projectsContainer = document.getElementById('projects');
        projectsContainer.innerHTML = '<p>Error loading projects. Please try again later.</p>';
    });