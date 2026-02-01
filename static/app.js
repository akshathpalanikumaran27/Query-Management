
document.addEventListener('DOMContentLoaded', () => {
    const salesTable = document.getElementById('sales-table');
    const salesTableHeader = salesTable.querySelector('thead');
    const salesTableBody = salesTable.querySelector('tbody');
    const queryInput = document.getElementById('query-input');
    const queryButton = document.getElementById('query-button');

    // Pagination elements
    const paginationContainer = document.getElementById('pagination-container');
    const prevButton = document.getElementById('prev-button');
    const nextButton = document.getElementById('next-button');
    const pageInfo = document.getElementById('page-info');

    // State management
    let currentQuery = '';
    let currentPage = 1;
    let totalRecords = 0;
    const recordsPerPage = 30;

    const renderTable = (data, headers) => {
        salesTableHeader.innerHTML = '';
        salesTableBody.innerHTML = '';

        if (!data || data.length === 0) {
            paginationContainer.style.display = 'none';
            const row = document.createElement('tr');
            const cell = document.createElement('td');
            cell.textContent = 'No data to display. Enter a query to begin.';
            cell.colSpan = 1; // Start with a single column for the message
            cell.style.textAlign = 'center';
            row.appendChild(cell);
            salesTableBody.appendChild(row);
            return;
        }

        paginationContainer.style.display = 'flex';
        const headerRow = document.createElement('tr');
        headers.forEach(headerText => {
            const header = document.createElement('th');
            header.textContent = headerText.charAt(0).toUpperCase() + headerText.slice(1).replace(/_/g, ' ');
            header.dataset.sort = headerText;
            headerRow.appendChild(header);
        });
        salesTableHeader.appendChild(headerRow);
        if(salesTableBody.rows.length > 0 && salesTableBody.rows[0].cells.length === 1){
            salesTableBody.rows[0].cells[0].colSpan = headers.length;
        }

        data.forEach(item => {
            const row = document.createElement('tr');
            headers.forEach(header => {
                const cell = document.createElement('td');
                cell.textContent = item[header] ?? '';
                row.appendChild(cell);
            });
            salesTableBody.appendChild(row);
        });
    };

    const updatePaginationControls = () => {
        const totalPages = Math.ceil(totalRecords / recordsPerPage);
        pageInfo.textContent = `Page ${currentPage} of ${totalPages > 0 ? totalPages : 1}`;

        prevButton.disabled = currentPage <= 1;
        nextButton.disabled = currentPage >= totalPages;
    };

    const executeQuery = async (query, page) => {
        if (!query.trim()) {
            renderTable([]);
            updatePaginationControls();
            return;
        }

        try {
            const response = await fetch('/query', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ query: query, page: page })
            });

            if (response.ok) {
                const result = await response.json();
                totalRecords = result.total_records;
                currentPage = result.page;
                renderTable(result.data, result.headers);
                updatePaginationControls();
            } else {
                const error = await response.json();
                alert(`Error: ${error.error}`);
            }
        } catch (error) {
            console.error('Error executing query:', error);
        }
    };

    queryButton.addEventListener('click', () => {
        currentQuery = queryInput.value.trim();
        executeQuery(currentQuery, 1);
    });

    prevButton.addEventListener('click', () => {
        if (currentPage > 1) {
            executeQuery(currentQuery, currentPage - 1);
        }
    });

    nextButton.addEventListener('click', () => {
        const totalPages = Math.ceil(totalRecords / recordsPerPage);
        if (currentPage < totalPages) {
            executeQuery(currentQuery, currentPage + 1);
        }
    });

    // Initial state
    renderTable([]);
    updatePaginationControls();
});
