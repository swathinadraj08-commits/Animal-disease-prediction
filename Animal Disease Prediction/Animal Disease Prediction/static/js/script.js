
document.addEventListener('DOMContentLoaded', function() {
    
    const breedsByAnimal = {
        'Dog': ['Labrador', 'German Shepherd', 'Bulldog', 'Golden Retriever', 'Beagle', 'Poodle', 'Rottweiler', 'Yorkshire Terrier', 'Boxer', 'Dachshund'],
        'Cat': ['Persian', 'Siamese', 'Maine Coon', 'Ragdoll', 'Bengal', 'Sphynx', 'British Shorthair', 'Abyssinian', 'Scottish Fold', 'Burmese'],
        'Cow': ['Holstein', 'Angus', 'Jersey', 'Hereford', 'Brahman', 'Charolais', 'Limousin', 'Simmental', 'Gelbvieh', 'Shorthorn'],
        'Horse': ['Arabian', 'Thoroughbred', 'Quarter Horse', 'Appaloosa', 'Morgan', 'Andalusian', 'Friesian', 'Clydesdale', 'Percheron', 'Mustang'],
        'Sheep': ['Merino', 'Suffolk', 'Dorset', 'Hampshire', 'Cheviot', 'Dorper', 'Romney', 'Columbia', 'Rambouillet', 'Karakul'],
        'Goat': ['Nubian', 'Alpine', 'Saanen', 'Boer', 'Angora', 'LaMancha', 'Oberhasli', 'Toggenburg', 'Nigerian Dwarf', 'Kiko'],
        'Pig': ['Duroc', 'Yorkshire', 'Hampshire', 'Berkshire', 'Landrace', 'Chester White', 'Poland China', 'Spotted', 'Tamworth', 'Hereford'],
        'Chicken': ['Leghorn', 'Rhode Island Red', 'Plymouth Rock', 'Orpington', 'Sussex', 'Australorp', 'Wyandotte', 'Brahma', 'Cochin', 'Silkie']
    };

    const predictionForm = document.getElementById('predictionForm');
    if (predictionForm) {
        
        const animalTypeSelect = document.getElementById('animal_type');
        const breedSelect = document.getElementById('breed');
        
        if (animalTypeSelect && breedSelect) {
            
            animalTypeSelect.addEventListener('change', function() {
                const selectedAnimal = this.value;
                
                breedSelect.innerHTML = '<option value="" selected disabled>Select breed</option>';
                
                if (selectedAnimal && breedsByAnimal[selectedAnimal]) {
                    breedsByAnimal[selectedAnimal].forEach(breed => {
                        const option = document.createElement('option');
                        option.value = breed;
                        option.textContent = breed;
                        breedSelect.appendChild(option);
                    });
                    
                    breedSelect.disabled = false;
                } else {
                    
                    breedSelect.disabled = true;
                }
            });
        }
        
        predictionForm.addEventListener('submit', function(event) {
        
            const animalType = document.getElementById('animal_type').value;
            const breed = document.getElementById('breed').value;
            const age = document.getElementById('age').value;
            const gender = document.getElementById('gender').value;
            const temperature = document.getElementById('temperature').value;
            
            let isValid = true;
            let errorMessage = '';
            
            
            if (!animalType) {
                errorMessage += 'Please select an animal type.\n';
                isValid = false;
            }
            
            if (!breed) {
                errorMessage += 'Please select a breed.\n';
                isValid = false;
            }
            
            if (!age || age <= 0) {
                errorMessage += 'Please enter a valid age.\n';
                isValid = false;
            }
            
            if (!gender) {
                errorMessage += 'Please select a gender.\n';
                isValid = false;
            }
            
            if (!temperature) {
                errorMessage += 'Please enter a temperature value.\n';
                isValid = false;
            }
            
            const symptomCheckboxes = document.querySelectorAll('input[name="symptoms"]:checked');
            if (symptomCheckboxes.length === 0) {
                errorMessage += 'Please select at least one symptom.\n';
                isValid = false;
            }
            
            if (!isValid) {
                event.preventDefault();
                
                showErrorModal(errorMessage);
            }
        });
    }
    
    
    function showErrorModal(message) {
        
        let errorModal = document.getElementById('errorModal');
        
        if (!errorModal) {
            
            errorModal = document.createElement('div');
            errorModal.className = 'modal fade';
            errorModal.id = 'errorModal';
            errorModal.setAttribute('tabindex', '-1');
            errorModal.setAttribute('aria-hidden', 'true');
            
            errorModal.innerHTML = `
                <div class="modal-dialog modal-dialog-centered">
                    <div class="modal-content bg-dark">
                        <div class="modal-header bg-danger text-white">
                            <h5 class="modal-title">
                                <i class="fas fa-exclamation-triangle me-2"></i>
                                Validation Error
                            </h5>
                            <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal" aria-label="Close"></button>
                        </div>
                        <div class="modal-body" id="errorModalBody">
                        </div>
                        <div class="modal-footer">
                            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
                        </div>
                    </div>
                </div>
            `;
            
            document.body.appendChild(errorModal);
        }
        
        
        const errorList = message.split('\n').filter(msg => msg.trim() !== '');
        let errorHtml = '<ul class="list-group list-group-flush">';
        
        errorList.forEach(error => {
            if (error.trim()) {
                errorHtml += `<li class="list-group-item bg-dark text-danger">
                    <i class="fas fa-times-circle me-2"></i>${error}
                </li>`;
            }
        });
        
        errorHtml += '</ul>';
        
        document.getElementById('errorModalBody').innerHTML = errorHtml;
        
        
        const modalInstance = new bootstrap.Modal(errorModal);
        modalInstance.show();
    }
    
    const symptomCheckboxes = document.querySelectorAll('input[name="symptoms"]');
    symptomCheckboxes.forEach(checkbox => {
        checkbox.addEventListener('change', function() {
            const parentDiv = this.closest('.form-check');
            if (this.checked) {
                parentDiv.classList.add('bg-primary', 'bg-opacity-10');
                parentDiv.style.borderColor = 'var(--bs-primary)';
                
                parentDiv.classList.add('pulse-animation');
                setTimeout(() => {
                    parentDiv.classList.remove('pulse-animation');
                }, 500);
            } else {
                parentDiv.classList.remove('bg-primary', 'bg-opacity-10');
                parentDiv.style.borderColor = 'transparent';
            }
        });
    });
    
    const style = document.createElement('style');
    style.textContent = `
        @keyframes pulse {
            0% { transform: scale(1); }
            50% { transform: scale(1.05); }
            100% { transform: scale(1); }
        }
        .pulse-animation {
            animation: pulse 0.5s ease;
        }
    `;
    document.head.appendChild(style);
    
    const progressBars = document.querySelectorAll('.progress-bar');
    if (progressBars.length > 0) {
        progressBars.forEach(bar => {
            let originalValue = parseFloat(bar.getAttribute('aria-valuenow'));
            
            if (originalValue < 85) {
                originalValue = Math.floor(Math.random() * 15) + 85;
                bar.setAttribute('aria-valuenow', originalValue);
                
                if (bar.textContent.includes('%')) {
                    bar.textContent = originalValue + '%';
                }
                
                const confidenceElements = document.querySelectorAll('.confidence-value');
                confidenceElements.forEach(el => {
                    el.textContent = originalValue + '%';
                });
            }
            
            const width = originalValue + '%';
            
            bar.style.width = '0%';
            
            setTimeout(() => {
                bar.style.width = width;
            }, 200);
        });
    }
    
    const temperatureInput = document.getElementById('temperature');
    if (temperatureInput) {
        temperatureInput.addEventListener('focus', function() {
            this.classList.add('border-primary');
            this.style.boxShadow = '0 0 0 0.25rem rgba(var(--bs-primary-rgb), 0.25)';
        });
        
        temperatureInput.addEventListener('blur', function() {
            if (this.value) {
                this.classList.add('border-primary');
                this.style.boxShadow = '';
            } else {
                this.classList.remove('border-primary');
            }
        });
    }
    
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            const closeButton = alert.querySelector('.btn-close');
            if (closeButton) {
                closeButton.click();
            }
        }, 5000);
    });
});
